import csv
import io
import os
import subprocess
import sys
from pathlib import Path

import pytest

from openhalal.__main__ import main


BOM_CATALOGUE = Path(__file__).with_name("catalogue_bom.csv")
PACKAGE_ROOT = Path(__file__).resolve().parents[1]


def run_redirected(args, tmp_path):
    """Run the CLI in a new process with stdout redirected to a file, as `openhalal ... > out` does.

    PYTHONIOENCODING=cp1252 gives stdout the encoding a redirected stdout has on Windows, on every platform.
    """
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONUTF8", "PYTHONIOENCODING", "PYTHONPATH")}
    env.update(PYTHONIOENCODING="cp1252", PYTHONPATH=str(PACKAGE_ROOT))
    out = tmp_path / "out.txt"
    with out.open("wb") as stdout:
        process = subprocess.run([sys.executable, "-m", "openhalal", *args], stdout=stdout, stderr=subprocess.PIPE,
                                 env=env, cwd=tmp_path, timeout=60)
    return process, out.read_bytes()


def test_csv_verdicts_and_original_columns(tmp_path, capsys):
    source = tmp_path / "products.csv"
    source.write_text('product,ingredients\n"one, two",pork gelatin\nthree,wine vinegar\nfour,\n', encoding="utf-8")
    main(["--csv", str(source)])
    rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
    assert list(rows[0]) == ["product", "ingredients", "verdict", "found", "rules"]
    assert rows[0] == {"product": "one, two", "ingredients": "pork gelatin", "verdict": "haram",
                       "found": "pork gelatin", "rules": "pork-gelatin"}
    assert [row["verdict"] for row in rows] == ["haram", "no_forbidden", "unknown"]
    assert rows[1]["found"] == rows[1]["rules"] == ""


def test_csv_bom_and_custom_column(capsys):
    assert BOM_CATALOGUE.read_bytes().startswith(b"\xef\xbb\xbf")
    main(["--csv", str(BOM_CATALOGUE), "--column", "contents"])
    rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
    assert rows[0]["product"] == "sample"
    assert rows[0]["contents"] == "pork gelatin"
    assert rows[0]["verdict"] == "haram"


def test_csv_missing_column(capsys):
    with pytest.raises(SystemExit) as error:
        main(["--csv", str(BOM_CATALOGUE)])
    assert error.value.code != 0
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "missing column 'ingredients'" in captured.err


def test_csv_tags_named_output_and_offline(tmp_path, capsys, monkeypatch):
    def forbid_network(*args, **kwargs):
        pytest.fail("CSV processing must not call the barcode network API")

    monkeypatch.setattr("openhalal.__main__.urllib.request.urlopen", forbid_network)
    source, output = tmp_path / "source.csv", tmp_path / "results.csv"
    source.write_text('ingredients,labels,additives\nsugar,," en:e120, "\nsalt," , en:halal ",\n', encoding="utf-8")
    output.write_text("previous content\n" * 30, encoding="utf-8")
    main(["--csv", str(source), "--labels-column", "labels", "--additives-column", "additives",
          "--output", str(output)])
    assert capsys.readouterr().out == ""
    with output.open(encoding="utf-8", newline="") as result:
        rows = list(csv.DictReader(result))
    # halal-finder: carmine (E120) is haram (Hanafi view, user 2026-12-20)
    assert [row["verdict"] for row in rows] == ["haram", "halal_certified"]
    assert rows[0]["additives"] == " en:e120, "
    assert rows[0]["found"] == "e120"


@pytest.mark.parametrize("alias_type", ["same", "hardlink", "symlink"])
def test_csv_refuses_to_overwrite_source(tmp_path, capsys, alias_type):
    source = tmp_path / "products.csv"
    original = b"ingredients\nsugar\n"
    source.write_bytes(original)
    if alias_type == "same":
        output = source
    elif alias_type == "hardlink":
        output = tmp_path / "hard-link.csv"
        output.hardlink_to(source)
    else:
        output = tmp_path / "symbolic-link.csv"
        output.symlink_to(source)
    with pytest.raises(SystemExit) as error:
        main(["--csv", str(source), "--output", str(output)])
    assert error.value.code != 0
    assert "must not overwrite the input file" in capsys.readouterr().err
    assert source.read_bytes() == output.read_bytes() == original


def test_csv_and_barcode_are_mutually_exclusive(capsys):
    with pytest.raises(SystemExit) as error:
        main(["--csv", str(BOM_CATALOGUE), "--barcode", "3103220009208"])
    assert error.value.code != 0
    assert "not allowed with argument" in capsys.readouterr().err


def test_csv_preserves_embedded_carriage_return_and_newline(tmp_path, capsys):
    source = tmp_path / "products.csv"
    source.write_bytes(b'product,ingredients\r\n"line1\rline2\nline3",salt\r\n')
    main(["--csv", str(source)])
    rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out, newline="")))
    assert len(rows) == 1
    assert rows[0]["product"] == "line1\rline2\nline3"


def test_csv_to_redirected_stdout_has_one_line_break_per_row(tmp_path):
    # csv.writer already ends rows with CRLF: a stdout that translates newlines wrote CR CR LF on Windows,
    # which spreadsheets and csv readers show as a blank row after every row.
    source = tmp_path / "simple.csv"
    source.write_bytes(b'ingredients\r\n"lard, sugar"\r\n"water, salt"\r\n')
    process, data = run_redirected(["--csv", str(source)], tmp_path)
    assert process.returncode == 0, process.stderr
    assert b"\r\r\n" not in data
    assert data == b'ingredients,verdict,found,rules\r\n"lard, sugar",haram,lard,pork\r\n"water, salt",no_forbidden,,\r\n'


def test_csv_to_redirected_stdout_keeps_line_breaks_inside_fields(tmp_path):
    source = tmp_path / "multiline.csv"
    source.write_bytes(b'product,ingredients\n"line1\nline2",salt\n')
    process, data = run_redirected(["--csv", str(source)], tmp_path)
    assert process.returncode == 0, process.stderr
    assert b'"line1\nline2"' in data
    rows = list(csv.DictReader(io.StringIO(data.decode("utf-8"), newline="")))
    assert rows[0]["product"] == "line1\nline2"


def test_csv_to_redirected_stdout_writes_any_script_in_utf8(tmp_path):
    source = tmp_path / "arabic.csv"
    source.write_text("ingredients\nلحم خنزير، سكر\n\"свинина, сахар\"\n", encoding="utf-8")
    process, data = run_redirected(["--csv", str(source)], tmp_path)
    assert process.returncode == 0, process.stderr
    rows = list(csv.DictReader(io.StringIO(data.decode("utf-8"), newline="")))
    assert [row["ingredients"] for row in rows] == ["لحم خنزير، سكر", "свинина, сахар"]
    assert [row["verdict"] for row in rows] == ["haram", "haram"]


@pytest.mark.parametrize("json_output", [False, True])
def test_single_list_to_redirected_stdout_writes_any_script_in_utf8(tmp_path, json_output):
    process, data = run_redirected(["لحم خنزير", *(["--json"] if json_output else [])], tmp_path)
    assert process.returncode == 0, process.stderr
    text = data.decode("utf-8")
    assert "خنزير" in text
    assert ('"verdict": "haram"' if json_output else "HARAM") in text


def test_error_message_in_any_script_is_printed(tmp_path):
    source = tmp_path / "products.csv"
    source.write_text("ingredients\nsalt\n", encoding="utf-8")
    process, data = run_redirected(["--csv", str(source), "--column", "مكونات"], tmp_path)
    assert process.returncode == 2
    assert data == b""
    assert b"missing column" in process.stderr
    assert b"Traceback" not in process.stderr

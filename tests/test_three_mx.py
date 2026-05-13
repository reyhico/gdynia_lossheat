import json
from src.gdynia_db.three_mx import parse_3mx_file

def test_parse_3mx(tmp_path):
    p=tmp_path/"a.3mx"
    p.write_text(json.dumps({"layers":[]}))
    assert parse_3mx_file(p)["layers"]==[]

from src.gdynia_db.address_utils import normalize_polish_text, split_street_house_number

def test_address_utils():
    assert normalize_polish_text("Świętojańska 10")=="swietojanska 10"
    s,n=split_street_house_number("Kwiatowa 12A")
    assert n=="12A"

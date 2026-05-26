from models.hayvan import Hayvan
def test_yas_kontrolu():
    hayvan = Hayvan("hera", "kedi", "melez", "gri",3,"bengi")
    assert hayvan.get_yas() == 3, "Hayvan dostumuzun yaş değeri yanlis!"
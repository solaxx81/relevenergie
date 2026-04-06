from relevenergie.hello_jy import hello_relevenergie


def test_hello_tagmaster():
    """Mise en place environnement de test"""
    assert hello_relevenergie() == "Hello Jean-Yves!"

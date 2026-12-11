"""Unit tests for the extended farmshop."""

import shop
from article import Article


def test_article_class_exists():
    """
    The class Article is a dataclass with name, price and stock.
    """
    article = Article('Kuhfladen', 99.45, 7)
    content = repr(article)
    assert content == 'Article(name=\'Kuhfladen\', price=99.45, stock=7)'


def test_class_article_value():
    """
    The property article_value returns price times stock.
    """
    article = Article('Kuhfladen', 99.45, 7)
    content = article.article_value
    assert content == 696.15


def test_list(monkeypatch):
    """
    The function main returns the list of articles with the updated stock.
    """
    inputs = iter(['Ei', '0.75', '30', 'Käse', '45.95', '7', 'Ei', '-4', 'Käse', '-1', 'Exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    article_list = repr(shop.main())
    assert article_list == '[Article(name=\'Ei\', price=0.75, stock=26), Article(name=\'Käse\', price=45.95, stock=6)]'


def test_shop_output(monkeypatch, capsys):
    """
    The stock of an existing article is printed.
    """
    inputs = iter(['Ei', '0.75', '30', 'Käse', '45.95', '7', 'Ei', '-4', 'Käse', '-1', 'Exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    shop.main()
    captured = capsys.readouterr()
    assert captured.out == 'Bestand     : 30\nBestand     : 7\n'


def test_output_inventory(monkeypatch, capsys):
    """
    The input 'Inventory' prints the value of each article and the total value.
    """
    inputs = iter(['Ei', '0.75', '30', 'Käse', '45.95', '7', 'Ei', '-4', 'Käse', '-1', 'Inventory', 'Exit'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    shop.main()
    captured = capsys.readouterr()
    assert captured.out == ('Bestand     : 30\n'
                            'Bestand     : 7\n'
                            'Ei : 19.5\n'
                            'Käse : 275.70000000000005\n'
                            'Gesamt : 295.20000000000005\n')

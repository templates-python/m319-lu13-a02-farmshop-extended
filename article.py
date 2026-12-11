"""Provides the dataclass Article."""

from dataclasses import dataclass


@dataclass
class Article:
    """
    An article in the farmshop.

    Attributes
    ----------
    name : str
        the name of the article
    price : float
        the price per unit
    stock : int
        the number of units in stock
    article_value : float
        the value of the stock (read only)
    """
    name: str
    price: float
    stock: int

    @property
    def article_value(self):
        """
        Calculates the value of the stock.
        :return: price times stock
        """
        return self.price * self.stock

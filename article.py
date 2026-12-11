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
    """
    name: str
    price: float
    stock: int

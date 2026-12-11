"""Main program of the farmshop: manages the articles and their stock."""

from article import Article


def main():
    """
    Reads article names, prices and quantities from the console until 'Exit' is entered.
    For an existing article the current stock is printed before the quantity is read.
    The input 'Inventory' prints the value of all articles.
    :return: list of all articles
    """
    article_list = []
    article_name = input('Artikelname > ')
    while article_name != 'Exit':
        if article_name == 'Inventory':
            handle_inventory(article_list)
            article_name = input('Artikelname > ')
            continue
        article = find_article(article_list, article_name)
        if article is None:
            article = Article(article_name, 0.0, 0)
            article_list.append(article)
            article.price = input_float('Preis       > ')
        else:
            print(f'Bestand     : {article.stock}')
        amount = input_int('Menge       > ')
        article.stock += amount
        article_name = input('Artikelname > ')
    return article_list


def handle_inventory(article_list):
    """
    Prints the value of each article and the total value of all articles.
    :param article_list: the list of articles
    :return: None
    """
    total = 0
    for article in article_list:
        total += article.article_value
        print(f'{article.name} : {article.article_value}')
    print(f'Gesamt : {total}')


def input_int(prompt):
    """
    Reads a whole number from the console until the input is valid.
    :param prompt: the prompt to be shown
    :return: the whole number
    """
    number = None
    while number is None:
        try:
            number = int(input(prompt))
        except ValueError:
            print('Please, enter a whole number!')
    return number


def input_float(prompt):
    """
    Reads a decimal number from the console until the input is valid.
    :param prompt: the prompt to be shown
    :return: the decimal number
    """
    number = None
    while number is None:
        try:
            number = float(input(prompt))
        except ValueError:
            print('Please, enter a real number!')
    return number


def find_article(article_list, name):
    """
    Searches an article by its name.
    :param article_list: the list of articles
    :param name: the name of the article to be found
    :return: the article or None if not found
    """
    for article in article_list:
        if article.name == name:
            return article
    return None


if __name__ == '__main__':
    main()

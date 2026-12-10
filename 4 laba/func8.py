from bs4 import BeautifulSoup
def f8():
    return BeautifulSoup("<b>Вроді працює</b>", "html.parser").text
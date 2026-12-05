# https://www.codewars.com/kata/51f2b4448cadf20ed0000386/train/python



#Complete the function/method so that it returns the url with anything after the anchor (#) removed.

#Examples
#"www.codewars.com#about" --> "www.codewars.com"
#"www.codewars.com?page=1" -->"www.codewars.com?page=1"


def remove_url_anchor(url):
    url = url.split("#")
    return url[0]


print(remove_url_anchor("https://www.codewars.com/kata/51f2b4448cadf#20ed0000386/train/python"))



import urllib
import urllib.request

try:
    site = urllib.request.urlopen('https://www.pudim.com.br/')       
except urllib.error.URLError:
    print('\033[mO site PUDIM não está acessível no momento.\033[m')
else:
    print('\033[1;36mConsegui acessar o site do PUDIM com sucesso!\033[m')
    print(site.read()) # lê oque tem no site
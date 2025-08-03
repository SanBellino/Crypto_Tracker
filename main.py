#Package import

from requests import Request, Session #HTTP requests
from requests.exceptions import ConnectionError, Timeout, TooManyRedirects # Error manager
import json #convert into json
import os #API and Webhook are stored in a file
import time #to put a timer to the cycle 
from discord_webhook import DiscordWebhook #Send messages on a discord channel

API_KEY = os.getenv("API_KEY") 
discord_webhook = os.getenv("DISCORD_WEBHOOK")

#Function that asks the user what kind of crypto they would like to receive the data of
def scegli_crypto():
 crypto_input = str(input('Type the "symbol" (example: BTC, ETH...) of the crypto you want the data of (Type "EXITNOW" to exit the program...): '))
 if crypto_input.upper() == "EXITNOW":
   exit()
 return crypto_input

#Function that  check the latest information about a crypto of choice thanks to the 'symbol' variable in the parameters, also finds the api key here
def find_crypto(crypto_input):
  url = 'https://pro-api.coinmarketcap.com/v1/cryptocurrency/quotes/latest?'
  parameters = {
  'symbol':f'{crypto_input}',
   }
  headers = {
  'Accepts': 'application/json',
  'X-CMC_PRO_API_KEY': f'{API_KEY}',
   }

  session = Session()
  session.headers.update(headers)
  
  #tries to make a GET call to the API and converts the answer into a dictionary/json (?)
  try:
    response = session.get(url, params=parameters)
    data = json.loads(response.text)
    #Gathers the requested data from the json, price, market cap etc...
    price = data['data'][crypto_input]['quote']['USD']['price']
    percent_change_24h = data['data'][crypto_input]['quote']['USD']['percent_change_24h']
    market_cap = data['data'][crypto_input]['quote']['USD']['market_cap']
    volume_24h = data['data'][crypto_input]['quote']['USD']['volume_24h']
    last_updated = data['data'][crypto_input]['last_updated']
    print(f"The price of {crypto_input.upper()} right now is ${price:.2f} USD.\n "  \
    f"24h Change: {percent_change_24h:.2f}% \n " \
    f"Market Cap: ${market_cap:,.2f}\n " \
    f"24h Volume: ${volume_24h:,.2f}\n "  \
    f"Last Updated: {last_updated}")
  #Prints an error if the connection fails
  except (ConnectionError, Timeout, TooManyRedirects) as e:
    print(e)
  #This variables creates a message for the discord webhook content
  message = f"The price of {crypto_input.upper()} right now is ${price:.2f} USD.\n "  \
  f"24h Change: {percent_change_24h:.2f}% \n " \
  f"Market Cap: ${market_cap:,.2f}\n " \
  f"24h Volume: ${volume_24h:,.2f}\n "  \
  f"Last Updated: {last_updated}"
  return message
  
    


crypto_input = scegli_crypto()


while True: 
     message = find_crypto(crypto_input)
     webhook = DiscordWebhook(url = discord_webhook, content=f'{message}')
     response = webhook.execute()
     time.sleep(60)




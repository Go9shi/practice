import requests

def send_request(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        return False
    

def search(url, data):
    response = requests.post(url, data)
    if response.status_code == 200:
        return response.json()
    else:
        return False

def main():
    url = 'https://swapi.dev/api/people/1'
    data = send_request(url)
    if not data: 
        print('Дела...')
        return
    print(data)
    print(data['name'])
    print(data['height'])
    print(data['mass'])
    print(data['hair_color'])

    planet = send_request(data['homeworld'])
    print(planet['name'])

    starship = send_request('https://swapi.dev/api/starships/?search=Millennium Falcon')
    pilots = starship['results'][0]['pilots']
    for i in pilots:
        i_data = send_request(i)
        print(i_data['name'])

main()


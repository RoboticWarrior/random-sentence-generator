from flask import Flask, render_template
from os import environ
from random import randint

app = Flask(__name__)


@app.route('/')
def main(): 
    return render_template('index.html')


@app.get('/random_sentence')
def random_sentence():
    nouns = ('He', 'She', 'The dog', 'The cat', 'The thing', "Dad's shoe", 'My foot', 'I', 'My neighbor', 'My dentist', 'The tax collector', 'My phone', 'My car', 'My house', 'My boss')
    verbs = ('put', 'ran', 'sat', 'jumped for joy', 'ate a hotdog', 'left the store', 'ate rice crispy', 'dove into the ocean', 'sold my food', 'six-sevened', "ate mom's meatloaf", 'bought a house', 'moved', 'ran', 'ducked', 'sat', 'barked', 'laughed', 'walked', 'swam', 'looked', 'back flipped', 'jumped')
    predicates = ('to the store.', 'on the cat.', 'on the dog.', 'for myself.', 'for them.', 'to insanity.', 'for freedom.', 'for the holidays.', 'just because.', 'at him.', 'at her.', 'at them.', 'for joy.', 'in front of them.', 'in the house.', 'on my neighbors cat.', 'on my car.', 'in the pool.', 'ontop the skyscraper.')
    def rand(lst: tuple) -> str: return lst[randint(0, len(lst) - 1)]

    return f'{rand(nouns)} {rand(verbs)} {rand(predicates)}'


if __name__ == '__main__':
    prod = environ.get('prod', 'false')
    print(prod)

    if prod == 'true':
        app.run()
        
    else:
        app.run(debug=True)
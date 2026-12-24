from flask import Flask, render_template
from os import environ
from random import randint

app = Flask(__name__)


@app.route('/')
def main(): 
    return render_template('index.html')


@app.get('/random_sentence')
def random_sentence():
    nouns = ('He', 'She', 'The dog', 'The cat', 'The thing', "Dad's shoe", 'My foot', 'I')
    verbs = ('put', 'ran', 'sat', 'jumped for joy', 'ate a hotdog', 'left the store', 'ate rice crispy', 'dove into the ocean', 'sold my food')
    predicates = ('to the store.', 'on the cat.', 'on the dog.', 'for myself.', 'for them.', 'to insanity.', 'for freedom.', 'for the holidays.', 'just because.')

    return f'{nouns[randint(0, len(nouns) - 1)]} {verbs[randint(0, len(verbs) - 1)]} {predicates[randint(0, len(predicates) - 1)]}'


if __name__ == '__main__':
    prod = environ.get('prod', 'false')
    print(prod)

    if prod == 'true':
        app.run()
        
    else:
        app.run(debug=True)
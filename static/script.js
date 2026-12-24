function generate() {
    const sentence = document.getElementById('sentence');

    fetch('/random_sentence').then(response => {
        if (response.ok) {
            return response.text();
        } else {
            console.log('failed to get random sentence response');
        }
    }).then(text => {
        sentence_response = text;
        sentence.style.display = 'inline';
        sentence.textContent = sentence_response;
    })
}
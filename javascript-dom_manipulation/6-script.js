fetch('https://swapi-api.hbtn.io/api/people/5/?format=json')
  .then(response => {
    if (!response.ok) {
      throw new Error('Could not load the character');
    }
    return response.json();
  })
  .then(character => {
    document.querySelector('#character').textContent = character.name;
  })
  .catch(error => console.error(error));

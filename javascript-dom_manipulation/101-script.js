document.addEventListener('DOMContentLoaded', () => {
  const language = document.querySelector('#language_code');
  const button = document.querySelector('#btn_translate');
  const hello = document.querySelector('#hello');
  let latestRequest = 0;

  button.addEventListener('click', async () => {
    const request = ++latestRequest;
    const code = language.value;
    hello.textContent = '';
    if (!code) return;

    try {
      const url = 'https://hellosalut.stefanbohacek.com/?lang=' + encodeURIComponent(code);
      const response = await fetch(url);
      if (!response.ok) throw new Error('Translation request failed');

      const data = await response.json();
      if (request === latestRequest) hello.textContent = data.hello;
    } catch (error) {
      console.error(error);
    }
  });
});

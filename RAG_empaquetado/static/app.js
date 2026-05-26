const fileInput = document.querySelector('.dropzone input[type="file"]');
const dropzone = document.querySelector('.dropzone');

if (fileInput && dropzone) {
  fileInput.addEventListener('change', () => {
    const file = fileInput.files[0];
    const label = dropzone.querySelector('.dropzone-text');
    if (file) {
      dropzone.classList.add('has-file');
      label.textContent = 'Archivo seleccionado: ' + file.name;
    } else {
      dropzone.classList.remove('has-file');
      label.textContent = 'Haz clic o arrastra tu .txt aqui';
    }
  });
}

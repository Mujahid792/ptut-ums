document.addEventListener('DOMContentLoaded', () => {
  const burger = document.querySelector('.ptut-hamburger');
  const sidebar = document.querySelector('.ptut-sidebar');
  if (burger && sidebar) burger.addEventListener('click', () => sidebar.classList.toggle('open'));

  // Upload zone preview
  const zone = document.querySelector('.upload-zone');
  if (zone) {
    const input = zone.querySelector('input[type=file]');
    zone.addEventListener('dragover', e => { e.preventDefault(); zone.classList.add('drag'); });
    zone.addEventListener('dragleave', () => zone.classList.remove('drag'));
    zone.addEventListener('drop', e => {
      e.preventDefault(); zone.classList.remove('drag');
      input.files = e.dataTransfer.files;
    });
  }
});
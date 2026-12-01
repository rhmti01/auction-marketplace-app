document.addEventListener('beforeinput', (event) => {
  if (!event.target.matches('input[data-toman]') || !event.inputType.startsWith('insert')) return;
  if (event.data && /[^0-9۰-۹٠-٩]/.test(event.data)) event.preventDefault();
});

document.addEventListener('paste', (event) => {
  if (!event.target.matches('input[data-toman]')) return;
  const text = event.clipboardData.getData('text');
  if (/[^0-9۰-۹٠-٩]/.test(text)) event.preventDefault();
});

document.addEventListener('drop', (event) => {
  if (!event.target.matches('input[data-toman]')) return;
  const text = event.dataTransfer.getData('text');
  if (/[^0-9۰-۹٠-٩]/.test(text)) event.preventDefault();
});

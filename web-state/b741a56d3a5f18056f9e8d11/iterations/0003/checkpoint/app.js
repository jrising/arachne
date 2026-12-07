document.getElementById('debugButton').addEventListener('click', function() {
  console.log('Button clicked!');
  const timeNow = new Date().toLocaleTimeString();
  document.getElementById('timeDisplay').textContent = 'Current time: ' + timeNow;
});

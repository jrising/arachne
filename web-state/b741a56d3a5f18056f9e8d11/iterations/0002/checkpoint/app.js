document.getElementById('debugButton').addEventListener('click', function() {
  console.log('Button clicked!');
  alert('Debug message: Button was clicked');
  const timeNow = new Date().toLocaleTimeString();
  document.getElementById('timeDisplay').textContent = 'Current time: ' + timeNow;
});

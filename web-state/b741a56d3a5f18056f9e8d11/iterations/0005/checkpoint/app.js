document.getElementById('debugButton').addEventListener('click', function() {
  console.log('Adventure started!');
  const timeNow = new Date().toLocaleTimeString();
  document.getElementById('timeDisplay').textContent = 'Current time: ' + timeNow;
  document.getElementById('portal').style.boxShadow = '0 0 20px #0f0';
});

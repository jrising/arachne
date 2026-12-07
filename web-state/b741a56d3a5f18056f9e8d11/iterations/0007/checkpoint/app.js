document.getElementById('startButton').addEventListener('click', function() {
  const playerName = document.getElementById('playerName').value || 'Adventurer';
  document.getElementById('greeting').textContent = 'Welcome, ' + playerName + '!';
  document.getElementById('portal').style.boxShadow = '0 0 20px #0f0';
  document.getElementById('monster').style.display = 'inline-block';
  console.log('Adventure started for ' + playerName);
});

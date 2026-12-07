let targetX = 100;
let targetY = 200;
const monsterSpeed = 5; // pixels per movement step
const catchThreshold = 30; // distance threshold for "catching"
let caught = false;

document.getElementById('startButton').addEventListener('click', function() {
  const playerName = document.getElementById('playerName').value || 'Adventurer';
  document.getElementById('greeting').textContent = 'Welcome, ' + playerName + '!';
  document.getElementById('portal').style.boxShadow = '0 0 20px #0f0';
  const monster = document.getElementById('monster');
  monster.style.display = 'inline-block';
  document.getElementById('caughtMessage').textContent = '';
  caught = false;
  console.log('Adventure started for ' + playerName);
});

document.addEventListener('mousemove', function(event) {
  const gameArea = document.getElementById('gameArea').getBoundingClientRect();
  // Center the target around the mouse pointer
  targetX = event.clientX - gameArea.left - 60; // monster is 120px wide, so 60px is half
  targetY = event.clientY - gameArea.top - 60;  // monster is 120px tall, so 60px is half
});

function moveMonster() {
  const monster = document.getElementById('monster');
  if (monster.style.display === 'inline-block') {
    let currentX = parseInt(monster.style.left, 10) || 0;
    let currentY = parseInt(monster.style.top, 10) || 0;
    const dx = targetX - currentX;
    const dy = targetY - currentY;
    const distance = Math.sqrt(dx * dx + dy * dy);
    if (distance > monsterSpeed) {
      const moveX = (dx / distance) * monsterSpeed;
      const moveY = (dy / distance) * monsterSpeed;
      currentX += moveX;
      currentY += moveY;
      monster.style.left = currentX + 'px';
      monster.style.top = currentY + 'px';
    }
    // Check if the monster is close enough to the pointer to be considered a "catch"
    if (distance <= catchThreshold && !caught) {
      document.getElementById('caughtMessage').textContent = 'The monster caught you!';
      monster.style.backgroundColor = '#f00'; // flash red
      setTimeout(() => {
        monster.style.backgroundColor = '#0a0'; // back to green
      }, 500);
      caught = true;
    }
  }
  requestAnimationFrame(moveMonster);
}
requestAnimationFrame(moveMonster);

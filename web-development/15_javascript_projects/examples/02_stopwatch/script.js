let startTime = 0;
let updatedTime = 0;
let difference = 0;
let timerInterval;
let running = false;
let laps = [];

const display = document.getElementById('display');
const lapsList = document.getElementById('lapsList');

document.getElementById('startBtn').addEventListener('click', () => {
    if (!running) {
        startTime = new Date().getTime() - difference;
        timerInterval = setInterval(updateTime, 10);
        running = true;
    }
});

document.getElementById('stopBtn').addEventListener('click', () => {
    if (running) {
        clearInterval(timerInterval);
        running = false;
    }
});

document.getElementById('resetBtn').addEventListener('click', () => {
    clearInterval(timerInterval);
    running = false;
    difference = 0;
    display.innerText = '00:00:00';
    laps = [];
    renderLaps();
});

document.getElementById('lapBtn').addEventListener('click', () => {
    if (running) {
        laps.push(display.innerText);
        renderLaps();
    }
});

function updateTime() {
    updatedTime = new Date().getTime();
    difference = updatedTime - startTime;
    
    let minutes = Math.floor((difference % (1000 * 60 * 60)) / (1000 * 60));
    let seconds = Math.floor((difference % (1000 * 60)) / 1000);
    let milliseconds = Math.floor((difference % 1000) / 10);
    
    minutes = (minutes < 10) ? "0" + minutes : minutes;
    seconds = (seconds < 10) ? "0" + seconds : seconds;
    milliseconds = (milliseconds < 10) ? "0" + milliseconds : milliseconds;
    
    display.innerText = minutes + ':' + seconds + ':' + milliseconds;
}

function renderLaps() {
    lapsList.innerHTML = '';
    laps.forEach((lap, index) => {
        let li = document.createElement('li');
        li.innerText = `Lap ${index + 1}: ${lap}`;
        lapsList.appendChild(li);
    });
}
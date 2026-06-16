const { exec } = require('child_process');

const pythonServer = exec('python3 -u media/radio.py');

pythonServer.stdout.on('data', (data) => {
    console.log(`${data.trim()}`);
});

pythonServer.stderr.on('data', (data) => {
    console.log(`[log]: ${data}`);
});

console.log("server is started. scan ip's in your tv.");
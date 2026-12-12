const panel = document.getElementById('mock');
const readings = { hr:['72 beats/min','Receiving','hs'], rr:['14 breaths/min','30 s estimate','rs'] };
function render(channel, value, status) {
  document.getElementById(channel).textContent = value;
  document.getElementById(readings[channel][2]).textContent = status;
}
panel.addEventListener('click',event=>{
  const mode=event.target.dataset.mode;
  if (!mode) return;
  if (mode === 'reset' || mode === 'stop') {
    for (const [channel,[value,status]] of Object.entries(readings)) {
      render(channel,mode==='reset'?value:'—',mode==='reset'?status:'Session ended');
    }
    for (const button of panel.querySelectorAll('button')) button.disabled = mode==='stop' && button.dataset.mode!=='reset';
  } else {
    render(mode,'—','Sensor disconnected');
    event.target.disabled=true;
  }
});

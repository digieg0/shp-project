const container = document.documentElement;
function scrollToBottom() {
    const isAtBottom = container.scrollHeight - container.scrollTop <= container.clientHeight + 50;
    if (isAtBottom) {
        window.scrollTo({
            top: container.scrollHeight,
            behavior: 'auto' 
        });
    }
}
const targetNode = document.body;
const config = { childList: true, subtree: true };

const observer = new MutationObserver((mutationsList) => {
    scrollToBottom();
});

observer.observe(targetNode, config);

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}
async function update() {
    const box = document.querySelector('#messages');
    let res = await (await fetch(document.URL + 'mes')).text();
    //console.log(res);
    let messages = JSON.parse(res);
    //console.log(messages);
    for (let i = box.children.length; i < messages.length; i++) {
        box.insertAdjacentHTML('beforeend', messages[i]);
    }
    console.log("update");
}
async function start_update() {
    while(true){
        update();
        await sleep(1000);
    }
}
start_update();
async function enter() {
    let text=document.getElementById('inp').value;
    if(text!=""){
        fetch(document.URL + 'add', {
            method: 'POST',
            credentials: 'include',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                "content": text
            })
        });
    }
    document.getElementById('inp').value="";
}
//enter();

const input = document.getElementById('inp');

input.addEventListener('keydown', function(event) {
    if (event.key === 'Enter') {
        enter();
    }
});
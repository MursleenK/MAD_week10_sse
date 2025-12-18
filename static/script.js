const app = new Vue({
    el: "#app",
    data: {
        mssg: ""
    },
    mounted(){
        this.loadEventSource()
    },
    methods: {
        // defined method in JS that waits for Server Sent EventSource. 
        loadEventSource(){ 
            const eventSource = new EventSource("/stream")
            //Usually our code listens to client events like click, hover. 
            //This will make our code listen to server event, and the code should listen for it on "/stream"
            eventSource.addEventListener("notify", function(event){
                const data = JSON.parse(event.data) 
                const container = document.getElementById("notify")
                const notification = document.createElement('div')
                notification.textContent=data.mssg
                container.prepend(notification)
            })
        },
        sendNotification() {
            fetch("/sendNotification", {
                method: "POST",
                headers: {
                    "Content-type": "application/json"
                },
                body: JSON.stringify({
                    mssg: this.mssg
                })
            }).then( res => res.json())
            .then( data => {
                if (data.status == "succ"){
                    console.log(data.mssg)
                }
                else{
                    console.error(data.mssg)
                }
            })
        }

    }
})
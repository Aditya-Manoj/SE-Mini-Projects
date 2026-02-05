let switchState = 0

function toggleSwitch() {
    console.log("Toggle triggered")
    if (document.getElementById("switchstate").innerHTML === "Switch is On") {
        document.getElementById("switchstate").innerHTML = "Switch is Off"
    }
    else {
        document.getElementById("switchstate").innerHTML = "Switch is On"
    }
}

function alertToggle() {
    alert("ToggleTriggered")
}
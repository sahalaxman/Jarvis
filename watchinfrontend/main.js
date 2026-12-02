$(document).ready(function () {
  $(".text").textillate({
    loop: true,
    sync: true,
    in: {
      effect: "bounceIn",
    },
    out: {
      effect: "bounceOut",
    },
  });

  var siriWave = new SiriWave({
    container: document.getElementById("siri-container"),
    width: 800,
    height: 200,
    style: "ios9",
    amplitude: "1",
    speed: "0.30",
    autostart: true,
  });

  // siri message animation
  $(".siri-message").textillate({
    loop: true,
    sync: true,
    in: {
      effect: "fadeInUp",
      sync: true,
    },
    out: {
      effect: "fadeOutUp",
      sync: true,
    },
  });

  //  Mic button click event :-

  $("#MicBtn").click(function () {
    // here this function will used, for the click mic button .....

    eel.playAssistantVoice(); // this methode will using call the function where we make it to sound effect...

    $("#Oval").attr("hidden", true); // This is the "hidden" attribuate which is true/false , cz when we click the mic button then this Oval part will be hidden and Siriwave part will shown...thats why we create this attributes and take their values true and false...

    $("#SiriWvae").attr("hidden", false);
    eel.allCommands();
  });

  // function PlayAssistant(message) {
  //   if (message != "") {
  //     $("#Oval").attr("hidden", true);
  //     $("#SiriWave").attr("hidden", false);
  //     eel.allCommands(message);
  //     $("#chatbox").val("");
  //     $("#MicBtn").attr("hidden", false);
  //     $("#SendBtn").attr("hidden", true);
  //   }
  // }

  // function ShowHideBtn(message) {
  //   if (message.length == 0) {
  //     $("#MicBtn").attr("hidden", false);
  //     $("#SendBtn").attr("hidden", true);
  //   } else {
  //     $("#MicBtn").attr("hidden", true);
  //     $("#SendBtn").attr("hidden", false);
  //   }
  // }

  // $("#chatbox").keyup(function () {
  //   let message = $("#chatbox").val();
  //   ShowHideBtn(message);
  // });

  // $("#SendBtn").click(function () {
  //   let message = $("#chatbox").val();
  //   ShowHideBtn(message);
  // });

  $(document).ready(function () {
    function PlayAssistant(message) {
      if (message != "") {
        $("#Oval").attr("hidden", true);
        $("#SiriWave").attr("hidden", false);
        eel.allCommands(message);
        $("#chatbox").val("");
        $("#MicBtn").attr("hidden", false);
        $("#SendBtn").attr("hidden", true);
      }
    }

    function ShowHideBtn(message) {
      if (message.length === 0) {
        $("#MicBtn").attr("hidden", false);
        $("#SendBtn").attr("hidden", true);
      } else {
        $("#MicBtn").attr("hidden", true);
        $("#SendBtn").attr("hidden", false);
      }
    }

    $("#chatbox").keyup(function () {
      let message = $("#chatbox").val();
      ShowHideBtn(message);
    });

    $("#SendBtn").click(function () {
      let message = $("#chatbox").val();
      PlayAssistant(message); // Added call to PlayAssistant function
      ShowHideBtn(message);
    });
  });
});

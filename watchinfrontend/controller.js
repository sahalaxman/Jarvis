$(document).ready(function () {
  // Displaying speaking message's.....
  eel.expose(DisplayMessage);
  function DisplayMessage(message) {
    $(".siri-message li:first").text(message);
    $(".siri-message").textillate("start");
  }

  // Again display starting hood..
  eel.expose(ShowHood);
  function ShowHood() {
    $("#Oval").attr("hidden", false);
    $("#Siriwave").attr("hidden", true);
  }
});

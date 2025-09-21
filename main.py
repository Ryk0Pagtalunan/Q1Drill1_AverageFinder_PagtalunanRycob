from pyscript import display, document

def ave_numbers(e):
    num1 = float(document.getElementById("score1").value)
    num2 = float(document.getElementById("score2").value)
    result = (num1 + num2) / 2 #average formula

    display(result, target="average", append=False) #Average
    if result >= 75:
        display("Yes", target="pass", append=False)
    else:
        display("No", target="pass", append=False)
        #Pass or Fail
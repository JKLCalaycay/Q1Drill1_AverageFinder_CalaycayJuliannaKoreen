from pyscript import document, display 

def solving_foraverage (e): #e for COMPUTATION
    grade1 = float(document.getElementById("input1").value)
    grade2 = float(document.getElementById("input2").value)
    average = (grade1 + grade2)/2

    display(f"Your average is {average}", target="Grade")

    #I used if else statements to see if someone passed or not

    if average >= 75:
        display("YAY! you passed", target="Status")

    else:
        display("AW! you failed...", target="Status")
	

import tkinter as tk
from game import Monster
import random

root=tk.Tk()
root.title('monster fight')
root.geometry('700x500')

monster1=Monster('loki',100,'axe',15)
monster2=Monster('thor',150,'sword',20)
status_label=tk.Label(root,text='click Attack to start',font=('Arial',12))
status_label.pack(pady=10)

m1_label=tk.Label(root,text=f'loki health:{monster1.health}')
m1_label.pack()

m2_label=tk.Label(root,text=f'thor health:{monster2.health}')
m2_label.pack()

#Labels = GUI version of print()

def attack():
    #global monster1,monster2

    if not monster1.is_alive() or not monster2.is_alive():
        return

    attacker, defender = random.choice(
        [(monster1, monster2), (monster2, monster1)]
    )

    damage = attacker.attack(defender)

    status_label.config(
        text=f"{attacker.name} attacks {defender.name} for {damage} damage"
    )

    m1_label.config(text=f"Loki Health: {monster1.health}")
    m2_label.config(text=f"Thor Health: {monster2.health}")

    if not defender.is_alive():
        status_label.config(text=f"🏆 {attacker.name} wins!")

attack_button = tk.Button(root, text="Attack", command=attack)
attack_button.pack(pady=20)
root.mainloop()



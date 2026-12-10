import modules

db = modules.base()
connecten = db.connect_to_db()


def my_dict():
    values_keys = {
        "nom": "give name: ",
        "prenom": "give prenom: ",
        "cin": "give cin of new adherent: ",
        "date_naissance": "give date de naissance: ",
        "telephone": "give telephone: ",
        "email": "give email: ",
        "date_inscription": "give date inscription: "
    }
    k = values_keys.keys()
    k = list(k)
    # return list
    v = values_keys.values()
    v = list(v)
    return values_keys, k, v


def add_adherent():
    try:
        values_keys, k, v = my_dict()
        addherent_object_list = []
        for i in range(len(values_keys)):
            k[i] = input(v[i])
            addherent_object_list.append(k[i])
        addherent_object = modules.adherent(*addherent_object_list)
        addherent_object.insert(connecten)
    except Exception as e:
        print("something wrong in add_herent function ,oop call or oop method logic:", e)


def update_adherent():
    try:
        values_keys, k, v = my_dict()
        cin_target = input("enter cin to filter by: ")
        inputes = int(input(
            "what you want to change ? \n\t0: nom \n\t 1:prenome\n\t 2:cin \n\t 3:date_naissance \n\t 4:telephone \n\t 5:email \n\t 6:date_inscription\n=====> "
        ))

        for i in range(7):
            if inputes == i:
                break
            # change only name or full change
        change_thing = k[i]
        # this is filter by
        # also no object nedded
        new_value = input(f"give new {change_thing}: ")
        modules.adherent("", "", "", "", "", "", "").update(
            connecten, change_thing, new_value, "cin", cin_target
        )
        print("done seccufuly")
    except Exception as e:
        print("somthing wrong in  update_adherent function or method *no object was created here*:", e)


def delet_adherent():
    try:
        values_keys, k, v = my_dict()
        inputes_for_delet = input("who you want to delet inter cin id: ")
        confirm = int(input(" are you sure (1: yes / 0: no): "))
        # oop delet method no object neded pass cin and say filter by
        if confirm == 1:
            modules.adherent("", "", "", "", "", "", "").delit(
                connecten, "cin", inputes_for_delet
            )
            print("done seccufuly")
    except Exception as e:
        print("somthing wrong delet_adherent *no object used here*: ", e)


def view_adherent():
    try:
        choice = int(input("1: show all \t 2: filter by cin/nom/prenom/telephone/date_inscription\n=====> "))
        helper = modules.adherent("", "", "", "", "", "", "")
        if choice == 1:
            helper.view(connecten)
        elif choice == 2:
            col = input("filter by (cin / nom / prenom / telephone / date_inscription): ")
            val = input(f"enter {col}: ")
            helper.view(connecten, col, val)
    except Exception as e:
        print("somthing wrong in view_adherent: ", e)


def main_menu(check):
    titel = "=====>GYM MANAGMENT SYTEM<===="
    chois_set = [
        "intializ the db:1",
        "add adherent:2",
        "update adherent:3",
        "delet adherent:4",
        "view adherent:5",
        "exit:6"
    ]
    print(titel)
    for i in chois_set:
        print(i, end="\n")
    user_chois = int(input("you r chois======>"))
    if user_chois == 1:
        demo_creat = int(input("creat database:1 \t start demo:2\n=====> "))
        if demo_creat == 1:
            db.generat_demo_frame(connecten, 0)
        elif demo_creat == 2:
            db.generat_demo_frame(connecten, 1)
    elif user_chois == 2:
        connecten.database = "salle_sport"
        add_adherent()
    elif user_chois == 3:
        connecten.database = "salle_sport"
        update_adherent()
    elif user_chois == 4:
        connecten.database = "salle_sport"
        delet_adherent()
    elif user_chois == 5:
        connecten.database = "salle_sport"
        view_adherent()
    elif user_chois == 6:
        check = 0
    return check


check = True
while check == True:
    check = main_menu(check)

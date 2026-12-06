import mysql.connector
from connection import fill,fillgenedata 



#================================================================================================================

#expermental stage
def gen():
   import connection

def add_adherent():
    pass


def update_adherent():
    pass


def delete_adherent():
    pass


def add_abonnement():
    pass


def add_paiement():
    pass


def manage_cours():
    pass


def manage_coach():
    pass


def manage_salle():
    pass


def manage_formule():
    pass


def reserver_cours():
    pass


def annuler_reservation():
    pass


def add_workout_mongo():
    pass


def add_avis_mongo():
    pass


# --- VIEW & CALCULATE FUNCTIONS ---
def view_adherent_profile():
    pass


def view_planning_places():
    pass


def view_abonnements_status():
    pass


def calc_revenu_et_solde():
    pass


def calc_stats_cours():
    pass


# ==========================================
#             MAIN IF / ELSE MENU
# ==========================================
def menu():
        while True:
            menu = input("Choose mode :\n 0======> connect <====== \n1==> edit\n  2==> view\n  3==> exit\n): ")
            if menu == "0":
                connection.con()
                print("connection done ")
                menu    
            if menu == "1":
                edit = (
                    input(
                        "\n--- EDIT MENU ---\n"
                        "1. Add Adherent\n"
                        "2. Update Adherent\n"
                        "3. Delete Adherent\n"
                        "4. New Abonnement (PL/SQL)\n"
                        "5. Add Paiement\n"
                        "6. Manage Cours (Add/Update/Delete)\n"
                        "7. Manage Coach (Add/Update/Delete)\n"

                        "\t8. Manage Salle (Add/Update/Delete)"
                        "\t9. Manage Formule (Add/Update/Delete)"
                        "\t10. Reserver Cours"
                        "\t11. Annuler Reservation"
                        "\t12. Add Workout (MongoDB)"
                        "\t13. Add Avis Cours (MongoDB)"
                        "\t14. go back"
                        "\tEnter choice: "
                    )
                    
                )

                if edit == "1":
                    add_adherent()
                elif edit == "2":
                    update_adherent()
                elif edit == "3":
                    delete_adherent()
                elif edit == "4":
                    add_abonnement()
                elif edit == "5":
                    add_paiement()
                elif edit == "6":
                    manage_cours()
                elif edit == "7":
                    manage_coach()
                elif edit == "8":
                    manage_salle()
                elif edit == "9":
                    manage_formule()
                elif edit == "10":
                    reserver_cours()
                elif edit == "11":
                    annuler_reservation()
                elif edit == "12":
                    add_workout_mongo()
                elif edit == "13":
                    add_avis_mongo()
                elif edit == "14":
                           continue
                    
                else:
                    print("Invalid edit choice.")

            elif menu == "2":
                view = (
                    input(
                        "\n--- VIEW & CALCULATE MENU ---\n"
                        "1. View Adherent Profile & Workouts\n"
                        "2. View Cours Planning & Remaining Places\n"
                        "3. View Active / Expired Abonnements\n"
                        "4. Calculate Revenue & Reste a Payer\n"
                        "5. Calculate Cours Fill Rate & Ratings\n"
                        "6. go back\n"
                        "Enter choice: "
                    )
                
                )

                if view == "1":
                    view_adherent_profile()
                elif view == "2":
                    view_planning_places()
                elif view == "3":
                    view_abonnements_status()
                elif view == "4":
                    calc_revenu_et_solde()
                elif view == "5":
                    calc_stats_cours()
                elif view == "6":
                      continue
                else:
                    print("Invalid view choice.")

            elif menu == "exit":
                print("Program closed.")
                break

            else:
                print("Invalid mode. Type 'edit', 'view', or 'exit'.")

//A4. Doti n veseli skaitļi. Noskaidrot, kāds ir mazākais skaitlis un cik ir skaitļu ar šādu vērtību.
// gt25029

#include <iostream>
#include <list>
#include <stdlib.h>
#include <time.h>
#include <algorithm>

using namespace std;
int main(){
    bool stadija=true;
    while (stadija==true){
        int ievade, sk, minelem, atkartojas=0;
        list<int> skaitli;
        srand(time(NULL));

        try{

            cout << "Ievadiet cik daudz skaitli bus virkne: ";
            cin >> ievade;    // Ievada virknes lielumu

            if (ievade<=0){throw runtime_error("Ievadiet veselu pozitivu skaitli!");}

            break;}

        catch (const runtime_error){cout << "Ievadiet veselu pozitivu skaitli";}


        for (int i=0; i<ievade; i++){   //Genere skaitlus kurus ieliek saraksta skaitli
            sk = rand()%21 -10;         // no -10 lidz 10
            skaitli.push_front(sk);
            }
        minelem = *min_element(skaitli.begin(), skaitli.end());  // Nosaka min elementu
        for(int num :skaitli){
            if (num == minelem){
                atkartojas++;
            }
        }

        cout << "Mazakais skaitlis virkne ir " << minelem << endl;
        cout << "Mazakais skaitlis atkartojas " << atkartojas << " reizes!" << endl;


        int turpinat;  //parbauda vai turpinat
        cout << "Ievadiet 1, ja velaties turpinat darbibu, bet ja ne, tad jebkuru skaitli! : ";
        cin >> turpinat;
        if (turpinat==1){stadija=true;}
            else {stadija=false; cout << "Darbiba ir beigusies!";}

    }

}

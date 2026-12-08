#include <iostream>
#include <string>
using namespace std;
int counting(int a,int b){
      return a + b;
    };

int Math_operation (int a,int b){
        int i=-1;
        while (a<b){
            cout<< "not yet"<<endl;
            a++;
            i--;
            if(b% a ==0){
                cout<<"found it"<<endl;
            }
        };
        return a;
    }    

int divider(int a ,int b){
    return a%b==0;
}
int main() {
    cout << Math_operation(5, 10);
    cout << counting(5, 10);
    return 0;
}

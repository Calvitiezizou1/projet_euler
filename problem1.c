
#include <stdio.h>
#include <stdlib.h>

int main(){
    int s = 0;
    for(int i = 0 ; i < 1000 ; i ++){
        if(i %3 == 0 ){
            s += i ;
        }
        else if ( i%5==0 ){
            s+=i;
        }
    }
    printf("%d", s);
    return 0;
}
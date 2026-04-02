#include <stdio.h>
#include <time.h>
#include <stdbool.h>
#include <unistd.h>
#include <windows.h>


int main(){
    time_t rawtime = 0;

    struct tm *pTime = NULL;
    bool isRuning = true;

    printf("DIGITAL CLOCK\n");

    while(isRuning){
        time(&rawtime);

        pTime = localtime(&rawtime);

        printf("\r%02d:%02d:%02d", pTime->tm_hour, pTime->tm_min, pTime->tm_sec);
        //            instead off (*pTime).tm_hour
        // \r = character return
        Sleep(1000);
    }
    return 0;
}
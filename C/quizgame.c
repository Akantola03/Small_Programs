# include <stdio.h>
#include <ctype.h>


int main() {

    char questions[][100] = {"Who is the current president of Finland?", 
                             "What year is it?", 
                             "What is the chemical symbol of coal?"};

    char options[][100] = {"A. Ismo Leikola\nB. Alexander Stubb\nC. Uuno Turhapuro", 
                           "A. 2020\nB. 1970\nC. 2025", 
                           "A. Ko\nB. Fe\nC. C"};

    char answerKey[] = {'B', 'C', 'C'};

    int questionCount = sizeof(questions) / sizeof(questions[0]);  

    char guess = '\0';
    int score = 0;

    printf("***QUIZ GAME!**\n");
    printf("To answer each question, type a letter and submit with Enter.\n\n\n");

    
    for(int i = 0; i < questionCount; i++){
        printf("\n%s\n", questions[i]);
        printf("%s\n", options[i]);
        printf("\nSubmit answer: ");
        scanf(" %c", &guess);

        guess = toupper(guess);

        if(guess == answerKey[i]){
            printf("CORRECT\n");
            score++;
        } else {
            printf("INCORRECT\n");
        }
    }   
    
    printf("\nYour score is: %d/%d\n", score, questionCount);
    
    if(score != questionCount){
        printf("The correct answers were: ");
        for(int i = 0; i < questionCount; i++){
            printf("%c ", answerKey[i]);
        }
    } else {
        printf("Perfect score!");
    }
    return 0;
}
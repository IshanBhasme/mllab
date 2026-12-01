#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

int main() {
    pid_t pid = fork();

    if (pid < 0) {
        printf("Fork failed");
    }
    else if (pid == 0) {
        printf("\nChild Process\n");
        printf("Child PID: %d\n", getpid());
        printf("Parent PID: %d\n", getppid());

        int sum = 0;
        for (int i = 1; i <= 5; i++)
            sum += i;

        printf("Sum = %d\n", sum);
    }
    else {
        printf("\nParent Process\n");
        printf("Parent PID: %d\n", getpid());

        printf("Square of 5 = %d\n", 5 * 5);

        wait(NULL);
        printf("Child process completed\n");
    }

    return 0;
}
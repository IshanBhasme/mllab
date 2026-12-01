#include <stdio.h>
#include <stdlib.h>

int main() {
    int n, request[100];
    int visited[100] = {0};
    int head, total = 0;

    printf("Enter number of requests: ");
    scanf("%d", &n);

    printf("Enter request queue:\n");
    for (int i = 0; i < n; i++)
        scanf("%d", &request[i]);

    printf("Enter initial head position: ");
    scanf("%d", &head);

    printf("\nSeek Sequence: %d", head);

    for (int count = 0; count < n; count++) {
        int min = 99999;
        int index = -1;

        for (int i = 0; i < n; i++) {
            if (!visited[i]) {
                int distance = abs(head - request[i]);

                if (distance < min) {
                    min = distance;
                    index = i;
                }
            }
        }

        visited[index] = 1;

        total += min;
        head = request[index];

        printf(" -> %d", head);
    }

    printf("\nTotal Head Movement = %d\n", total);

    return 0;
}
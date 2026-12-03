#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main() {
    // List of allowed characters
    char characters[] = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#%&@";
    char password[9]; // 8 chars + 1 for '\0' (null terminator)
    int i;

    // Initialize random number generator
    srand(time(0));

    // Generate 8 random characters
    for (i = 0; i < 8; i++) {
        int index = rand() % (sizeof(characters) - 1); // pick random index
        password[i] = characters[index];
    }

    password[8] = '\0'; // end the string

    // Show the password
    printf("Your strong password is: %s\n", password);

    return 0;
}


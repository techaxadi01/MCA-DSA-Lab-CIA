#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int val;
    struct Node *next;
} Node;

Node* create(int val);
Node* insert(Node* head, int val);
Node* delete_node(Node* head, int val);
void display(Node* head);
int size(Node* head);

int main(void) {
    int n, id, del_id, i;
    Node *head = NULL;

    printf("Enter the no of songs: ");
    if (scanf("%d", &n) != 1 || n < 0) {
        return 1;
    }

    printf("Enter the song IDs:\n");
    for (i = 0; i < n; i++) {
        if (scanf("%d", &id) != 1) {
            return 1;
        }
        head = insert(head, id);
    }

    printf("Playlist: ");
    display(head);

    printf("Enter the song ID to delete: ");
    if (scanf("%d", &del_id) != 1) {
        return 1;
    }
    head = delete_node(head, del_id);

    printf("After removal: ");
    display(head);

    printf("Songs remaining: %d\n", size(head));

    /* Free remaining nodes */
    while (head != NULL) {
        Node *temp = head;
        head = head->next;
        free(temp);
    }

    return 0;
}

Node* create(int val) {
    Node *new_node = (Node *)malloc(sizeof(Node));
    if (new_node == NULL) {
        printf("Memory allocation failed\n");
        exit(1);
    }
    new_node->val = val;
    new_node->next = NULL;
    return new_node;
}

Node* insert(Node* head, int val) {
    Node *new_node = create(val);
    Node *curr;

    if (head == NULL) {
        return new_node;
    }

    curr = head;
    while (curr->next != NULL) {
        curr = curr->next;
    }
    curr->next = new_node;
    return head;
}

Node* delete_node(Node* head, int val) {
    Node *curr, *temp;

    if (head == NULL) {
        printf("No element in list\n");
        return NULL;
    }

    if (head->val == val) {
        temp = head;
        head = head->next;
        free(temp);
        return head;
    }

    curr = head;
    while (curr->next != NULL && curr->next->val != val) {
        curr = curr->next;
    }

    if (curr->next == NULL) {
        printf("Not found!\n");
        return head;
    }

    temp = curr->next;
    curr->next = temp->next;
    free(temp);
    return head;
}

void display(Node* head) {
    Node *curr;

    if (head == NULL) {
        printf("Empty\n");
        return;
    }

    curr = head;
    while (curr != NULL) {
        if (curr->next != NULL) {
            printf("%d -> ", curr->val);
        } else {
            printf("%d\n", curr->val);
        }
        curr = curr->next;
    }
}

int size(Node* head) {
    int sz = 0;
    Node *curr = head;
    while (curr != NULL) {
        sz++;
        curr = curr->next;
    }
    return sz;
}

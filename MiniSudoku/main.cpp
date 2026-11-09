#include<bits/stdc++.h>
using namespace std;
vector<vector<int>>board(4,vector<int>(4,0));
bool win = false,lose = false;

// Print the sudoku board
void printboard(){
    for(int i = 0;i<4;i++){
        cout << "\n";
        for(int j = 0;j<4;j++){
            cout << board[i][j] << " ";
        }
        cout << "\n";
    }
}

// Check for no duplicates in the same row or column
bool check(){
    for(int i = 0;i<4;i++){
        vector<int>col(5,0);
        for(int j = 0;j<4;j++){
            if(board[j][i]){
                col[board[j][i]]++;
                if(col[board[j][i]] > 1){
                    return false;
                }
            }
        }
    }

    for(int i = 0;i<4;i++){
        vector<int>row(5,0);
        for(int j = 0;j<4;j++){
            if(board[i][j]){
                row[board[i][j]]++;
                if(row[board[i][j]] > 1){
                    return false;
                }
            }
        }
    }
    // Check 2x2 subgrids
    int rowMask[4] = {0};
    int colMask[4] = {0};
    int blockMask[4] = {0};

    for (int i = 0; i < 4; i++) {
        for (int j = 0; j < 4; j++) {
            int val = board[i][j];
            if (val == 0) continue;

            // Shift 1 by 'val' to create a bitmask (e.g., val 3 -> 00001000)
            int bit = 1 << val;
            
            // Calculate the 1D index of the 2x2 block (0, 1, 2, or 3)
            int blockIdx = (i / 2) * 2 + (j / 2);

            // If the bit is already set in the row, col, or block, it's a duplicate
            if ((rowMask[i] & bit) || (colMask[j] & bit) || (blockMask[blockIdx] & bit)) {
                return false; 
            }

            // Mark the number as seen by setting the bit
            rowMask[i] |= bit;
            colMask[j] |= bit;
            blockMask[blockIdx] |= bit;
        }
    }
    return true;
}

bool valcheck(string val){
    if(val.size() != 3){
        cout << "Enter a valid string which is equal to length 3:" << endl;
        return false;
    }
    int i = val[0] - '0',j = val[1] - '0',num = val[2] - '0';
    if(i >= 0 && i <= 3 && j >= 0 && j <= 3 && num >= 1 && num <= 4){
        if(board[i][j] == 0){
            board[i][j] = num;
            if(!check()){
                cout << "Duplicate values\n";
                lose = true;
                return false;
            }
        }
        else{
            cout << "The index is already filled\n";
            return false;
        }
        return true;
    }
    return false;
}

bool minisudoku(){
    for(int i = 0;i<4;i++){
        vector<int>r(5,0);
        for(int j = 0;j<4;j++){
            if(!board[i][j]){
                return false;
            }
        }
    }
    return true;
}

int main(){
    board[0][0] = 1;
    board[0][3] = 4;
    board[1][1] = 2;
    board[1][2] = 3;
    board[2][1] = 4;
    board[2][2] = 1;
    board[3][0] = 3;
    board[3][3] = 2;
    cout << "Print initial sudoku board\n";
    printboard();
    cout << "Lets lay out intial rules of the game\n";
    cout << "Each row and col contains unique elements\n";
    cout << "To enter any value in any empty cell place the cells address as 10 or 20 followed by the value 4,i.e. the value at the index 104.\n104 places in the second row first cell 4.\n";

    // _________________________
    // |    1|     |     |    4|
    // |_____|_____|_____|_____|
    // |     |   2 |    3|     |
    // |_____|_____|_____|_____|
    // |     |   4 |    1|     |
    // |_____|_____|_____|_____|
    // |    3|     |     |    2|
    // |_____|_____|_____|_____|
    string val = "";
    while(!win){
        bool f = true;
        while(f){
            cout << "Enter val to be inserted with Cell number\n";
            cin >> val;
            if(!valcheck(val)){
                if(lose){
                    cout << "GAME OVER ,YOU LOSE\n";
                    return 0;
                }
                cout << "Enter range values like 0th based index value for cell and value between 1 to 4 for insertion value and the cells which are empty\n";
            }
            else{
                f = false;
            }
        }
        if(minisudoku()){
            win = true;
            f = false;
        }
        if(lose){
            cout << "GAME OVER ,YOU LOSE\n";
            return 0;
        }
        printboard();
    }
    cout << "GAME OVER ,YOU WON\n";
    return 0;
}

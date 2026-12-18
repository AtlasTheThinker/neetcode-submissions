
class Solution {
    public boolean isValidSudoku(char[][] board) {
        boolean isValid = true;
        Set<Character>[] boxMaps = new HashSet[9];
        Set<Character>[] rowMaps = new HashSet[9];
        Set<Character>[] colMaps = new HashSet[9];
        for(int row = 0; row < board.length; ++row) {
            for (int col = 0; col < board.length; ++col) {
                if (board[row][col] == '.') continue;
                if (rowMaps[row] == null) {
                    rowMaps[row] = new HashSet<>();
                } 
                if (rowMaps[row].contains(board[row][col])) {
                    return false;
                } else {
                    rowMaps[row].add(board[row][col]);
                }
                if (colMaps[col] == null) {
                    colMaps[col] = new HashSet<>();
                }
                if (colMaps[col].contains(board[row][col])) {
                    return false;
                } else {
                    colMaps[col].add(board[row][col]);
                }
                int boxId = (row / 3) * 3 + (col / 3);
                if (boxMaps[boxId] == null) {
                    boxMaps[boxId] = new HashSet<>();
                } 
                if (boxMaps[boxId].contains(board[row][col])) {
                    return false;
                } else {
                    boxMaps[boxId].add(board[row][col]);
                }
            }
        }

        return isValid;
    }
}

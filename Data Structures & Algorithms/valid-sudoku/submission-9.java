
class Solution {
    public boolean isValidSudoku(char[][] board) {
        Set<Character>[] boxMaps = new HashSet[9];
        Set<Character>[] colMaps = new HashSet[9];
        Set<Character>[] rowMaps = new HashSet[9];
        for (int i = 0; i < 9; i++) {
            rowMaps[i] = new HashSet<>();
            colMaps[i] = new HashSet<>();
            boxMaps[i] = new HashSet<>();
        }
        for(int row = 0; row < board.length; ++row) {
            for (int col = 0; col < board.length; ++col) {
                char cell = board[row][col];
                if (cell == '.') continue;
                int boxId = (row / 3) * 3 + (col / 3);
                if (!rowMaps[row].add(cell) || !colMaps[col].add(cell) || !boxMaps[boxId].add(cell)) return false;
            }
        }
        return true;
    }
}

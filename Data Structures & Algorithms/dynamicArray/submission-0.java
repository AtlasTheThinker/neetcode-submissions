class DynamicArray {
    private int[] list;
    private int length;
    private int capacity;

    public DynamicArray(int capacity) {
        if (capacity > 0) {
            this.capacity = capacity;
            this.length = 0;
            this.list = new int[capacity];
        } else {
            throw new IllegalArgumentException("capasity must be greater than 0");
        }
    }

    public int get(int i) {
        if (i >= 0 && i <= this.length) {
            return list[i];
        } else {
            throw new IllegalArgumentException("capasity must be greater than 0");
        }
    }

    public void set(int i, int n) {
        if (i >= 0 || i <= this.length) {
            this.list[i] = n;
        }

    }

    public void pushback(int n) {
        if (this.capacity == this.length) {
            this.resize();
        }
        this.list[this.length] = n;
        this.length++;
    }

    public int popback() {
        if (this.length > 0) {
            this.length--;
            return this.list[this.length];
        } else {
            throw new IllegalArgumentException("capasity must be greater than 0");
        }
    }

    private void resize() {
        this.capacity *= 2;
        int[] newList = new int[this.capacity];
        for (int i = 0; i < this.length; ++i) {
            newList[i] = this.list[i];
        }
        this.list = newList;
    }

    public int getSize() {
        return this.length;
    }

    public int getCapacity() {
        return this.capacity;
    }
}

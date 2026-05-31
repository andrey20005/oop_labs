package andrey20005.stack;

public class ResizableArrayStack<T> extends ArrayStack<T> {
    private int capacity;

    public ResizableArrayStack(int initialCapacity) {
        super(initialCapacity); // Вызываем конструктор родителя
        this.capacity = initialCapacity;
    }

    public ResizableArrayStack() {
        this(10);
    }

    private void resize() {
        int newCapacity = capacity * 2;
        Object[] newData = new Object[newCapacity];
        
        System.arraycopy(data, 0, newData, 0, size);
        
        data = newData;
        capacity = newCapacity;
    }

    @Override
    public void push(T element) throws StackOverflowException {
        if (size == capacity) {
            resize();
        }
        data[size++] = element;
    }
}
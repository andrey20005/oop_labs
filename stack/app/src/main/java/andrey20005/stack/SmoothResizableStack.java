package andrey20005.stack;

public class SmoothResizableStack<T> implements Stack<T> {
    private Object[] data;
    private int capacity;
    private int size = 0;
    private Object[] oldData;

    public SmoothResizableStack(int initialCapacity) {
        if (initialCapacity < 1) throw new IllegalArgumentException("Capacity must be >= 1");
        data = new Object[initialCapacity];
        capacity = initialCapacity;
    }

    public SmoothResizableStack() {
        this(10);
    }

    // Приватный метод: переносит элемент из oldData в data по индексу idx
    private void migrate(int idx) {
        if (oldData == null || idx < 0 || idx >= oldData.length) return;
        
        data[idx] = oldData[idx];
    }

    @Override
    public void push(T element) throws StackOverflowException {
        // 1. Если место закончилось – создаём новый массив, старый сохраняем
        if (size == capacity) {
            oldData = data;
            capacity *= 2;
            data = new Object[capacity];
        }

        // 2. Плановая миграция: копируем элемент, соответствующий текущему прогрессу
        if (oldData != null) {
            migrate(size - oldData.length);
        }

        data[size++] = element;
    }

    @SuppressWarnings("unchecked")
    @Override
    public T pop() throws EmptyStackException {
        if (size <= 0) throw new EmptyStackException();
        
        int idx = size - 1;
        migrate(idx); // Ленивая миграция именно того элемента, который сейчас удаляем
        
        T item = (T) data[idx];
        data[idx] = null; // помощь GC
        size--;
        return item;
    }

    @SuppressWarnings("unchecked")
    @Override
    public T get(int n) throws NoSuchElementException {
        int idx = size - n - 1;
        if (idx < 0) throw new NoSuchElementException();
        
        migrate(idx);
        return (T) data[idx];
    }

    @Override
    public String toString() {
        if (size == 0) return "[]";
        StringBuilder sb = new StringBuilder("[");
        for (int i = size - 1; i >= 0; i--) {
            migrate(i);
            sb.append(data[i]).append(i == 0 ? "]" : ", ");
        }
        return sb.toString();
    }
}
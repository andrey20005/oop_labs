package andrey20005.stack;

public class ArrayStack<T> implements Stack<T> {
    protected Object[] data;
    protected int size = 0;
    protected final int l;

    public ArrayStack(int l) {
        data = new Object[l];
        this.l = l;
    }

    @Override
    public void push(T element) throws StackOverflowException {
        if (size >= l) throw new StackOverflowException();
        data[size++] = element;
    }

    @SuppressWarnings("unchecked")
    @Override
    public T pop() throws EmptyStackException {
        if (size <= 0) throw new EmptyStackException();
        return (T) data[--size];
    }

    @SuppressWarnings("unchecked")
    @Override
    public T get(int n) throws NoSuchElementException {
        if (size-n-1 < 0) throw new NoSuchElementException();
        return (T) data[size-n-1];
    }

    @SuppressWarnings("unchecked")
    @Override
    public T peek() throws EmptyStackException {
        if (size <= 0) throw new EmptyStackException();
        return (T) data[size - 1];
    }

    @Override
    public String toString() {
        if (size == 0) return "[]";
        StringBuilder sb = new StringBuilder("[");
        for (int i = size - 1; i >= 0; i--) {
            sb.append(data[i]).append(i == 0 ? "]" : ", ");
        }
        return sb.toString();
    }
}

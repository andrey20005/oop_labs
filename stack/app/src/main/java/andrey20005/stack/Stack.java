package andrey20005.stack;

public interface Stack<T> {
    public void push(T element) throws StackOverflowException;

    public T pop() throws EmptyStackException;

    // получить n-ый элемент с конца. n=0 это самый верхний элемент
    public T get(int n) throws NoSuchElementException;

    public default T peek() throws EmptyStackException {
        try { return get(0); }
        catch (NoSuchElementException e) {
            throw new EmptyStackException();
        }
    }
}

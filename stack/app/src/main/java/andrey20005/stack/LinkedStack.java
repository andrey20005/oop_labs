package andrey20005.stack;

public class LinkedStack<T> implements Stack<T> {
    private static class Node<E> {
        E item;
        Node<E> next;
        Node(E item, Node<E> next) {
            this.item = item;
            this.next = next;
        }
    }

    private Node<T> top;
    private int size = 0;

    @Override
    public void push(T element) {
        top = new Node<>(element, top);
        size++;
    }

    @Override
    public T pop() throws EmptyStackException {
        if (top == null) throw new EmptyStackException();
        T item = top.item;
        top = top.next;
        size--;
        return item;
    }

    @Override
    public T get(int n) throws NoSuchElementException {
        if (n < 0 || top == null) throw new NoSuchElementException();
        Node<T> current = top;
        for (int i = 0; i < n; i++) {
            if (current.next == null) throw new NoSuchElementException();
            current = current.next;
        }
        return current.item;
    }

    @Override
    public T peek() throws EmptyStackException {
        if (top == null) throw new EmptyStackException();
        return top.item;
    }

    @Override
    public String toString() {
        if (top == null) return "[]";
        StringBuilder sb = new StringBuilder("[ ");
        Node<T> current = top;
        sb.append(current.item);
        current = current.next;
        while (current != null) {
            sb.append(", ").append(current.item);
            current = current.next;
        }
        sb.append(" ]");
        return sb.toString();
    }
}
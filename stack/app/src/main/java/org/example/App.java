package org.example;

import andrey20005.stack.ArrayStack;
import andrey20005.stack.ResizableArrayStack;
import andrey20005.stack.SmoothResizableStack;
import andrey20005.stack.EmptyStackException;
import andrey20005.stack.LinkedStack;
import andrey20005.stack.NoSuchElementException;
import andrey20005.stack.StackOverflowException;

public class App {

    public static void main(String[] args) {
        System.out.println("--- Testing ArrayStack (Fixed Capacity) ---");
        ArrayStack<String> arrayStack = new ArrayStack<>(3);
        try {
            arrayStack.push("A");
            System.out.println("Push A. Stack: " + arrayStack); // [A]

            arrayStack.push("B");
            System.out.println("Push B. Stack: " + arrayStack); // [B, A]

            arrayStack.push("C");
            System.out.println("Push C. Stack: " + arrayStack); // [C, B, A]

            arrayStack.push("D"); 
        } catch (StackOverflowException e) {
            System.err.println("SUCCESS: Caught expected StackOverflowException: " + e.getMessage());
        } catch (EmptyStackException | NoSuchElementException e) {
            e.printStackTrace();
        }

        try {
            String popped = arrayStack.pop();
            System.out.println("Pop operation: " + popped); // C
            System.out.println("After pop. Stack: " + arrayStack); // [B, A]
            
            // Проверяем элемент под верхом (peek)
            String peeked = arrayStack.peek();
            System.out.println("Peek operation: " + peeked); // B

        } catch (Exception e) {
             e.printStackTrace();
        }


        System.out.println("\n--- Testing ResizableArrayStack ---");
        ResizableArrayStack<Integer> dynamicStack = new ResizableArrayStack<>(2);

        dynamicStack.push(10);
        System.out.println("Push 10. Stack: " + dynamicStack);

        dynamicStack.push(20);
        System.out.println("Push 20. Stack: " + dynamicStack);

        dynamicStack.push(30);
        System.out.println("Push 30 (Trigger Resize). Stack: " + dynamicStack);

        dynamicStack.push(40);
        System.out.println("Push 40. Stack: " + dynamicStack);

        for (int i = 0; i < 60; i++) {
            dynamicStack.push(i);
        }
        System.out.println("Add 60 elements: " + dynamicStack);

        dynamicStack.pop(); dynamicStack.pop(); dynamicStack.pop(); dynamicStack.pop(); 

        System.out.println("After 4 pop: " + dynamicStack);


        System.out.println("\n--- Testing LinkedStack ---");
        LinkedStack<String> ls = new LinkedStack<>();
        try {
            // Проверяем базовый порядок LIFO
            ls.push("first");
            ls.push("second");
            ls.push("third");
            System.out.println("Stack: " + ls);           // [third, second, first]
            
            // peek не меняет стек
            System.out.println("Peek: " + ls.peek());     // third
            System.out.println("Stack after peek: " + ls); // всё ещё [third, second, first]
            
            // pop удаляет верхний элемент
            System.out.println("Pop: " + ls.pop());       // third
            System.out.println("After pop: " + ls);       // [second, first]
            
            // get(n): n=0 — вершина, n=1 — следующий
            System.out.println("get(0): " + ls.get(0));   // second
            System.out.println("get(1): " + ls.get(1));   // first
            
        } catch (Exception e) {
            System.err.println("Error in LinkedStack test: " + e.getMessage());
            e.printStackTrace();
        }
        
        // Проверка исключений на пустом стеке
        try {
            LinkedStack<Integer> empty = new LinkedStack<>();
            empty.pop();
        } catch (EmptyStackException e) {
            System.out.println("OK: LinkedStack.pop() on empty throws EmptyStackException");
        }
        
        try {
            LinkedStack<String> small = new LinkedStack<>();
            small.push("only");
            small.get(10); // выход за границы
        } catch (NoSuchElementException e) {
            System.out.println("OK: LinkedStack.get(10) throws NoSuchElementException");
        }


        System.out.println("\n--- Testing SmoothResizableStack ---");
        SmoothResizableStack<Integer> ss = new SmoothResizableStack<>(2);
        
        // Добавляем элементы, чтобы сработало расширение
        for (int i = 1; i <= 8; i++) {
            ss.push(i * 10);
            System.out.println("Push " + (i*10) + ": " + ss);
        }
        
        // Проверяем, что порядок сохранился после резайзов
        System.out.println("\nPopping all elements:");
        try {
            while (true) {
                System.out.println("Pop: " + ss.pop());
            }
        } catch (EmptyStackException e) {
            System.out.println("Stack is empty, done.");
        }
        
        // Быстрый стресс-тест: много push подряд
        System.out.println("\nStress test: 50 pushes");
        try {
            SmoothResizableStack<String> stress = new SmoothResizableStack<>(1);
            for (int i = 0; i < 50; i++) {
                stress.push("item-" + i);
            }
            // Проверяем вершину и "дно"
            if ("item-49".equals(stress.peek()) && "item-0".equals(stress.get(49))) {
                System.out.println("OK: Stress test passed, order is correct");
            } else {
                System.err.println("FAIL: Order corrupted after stress test");
            }
        } catch (Exception e) {
            e.printStackTrace();
        }
        
        // Исключение на пустом
        try {
            new SmoothResizableStack<Double>().peek();
        } catch (EmptyStackException e) {
            System.out.println("OK: SmoothResizableStack.peek() on empty throws EmptyStackException");
        }
    }
}

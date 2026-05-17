# Fase 5 - Problema 3 Inventario

Este repositorio contiene la solución en Python del Problema 3 de la Fase 5 - Evaluación Final POA del curso Fundamentos de Programación.

## Problema seleccionado

Se requiere una herramienta para auditar el inventario y decidir qué artículos necesitan ser reabastecidos.

## Descripción de la solución

El programa utiliza una matriz con artículos del inventario. Cada artículo contiene código, nombre, stock actual y stock mínimo requerido.

Se creó una función llamada `calcular_pedido`, la cual determina la cantidad exacta que debe pedirse para cada artículo.

Si el stock actual es menor al stock mínimo, se calcula la diferencia. Si el stock actual es suficiente, la cantidad a pedir es cero.

## Archivo principal

- problema3_inventario.py

## Lenguaje utilizado

Python

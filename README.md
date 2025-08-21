# 💰 Pago Neto de un Trabajador

## 🆔 Identificador

Algo_Problema_Ejemplo_CálculoSalarialPagoNeto_1.0.0

## 📝 Descripción

Este algoritmo tiene por objeto calcular el pago neto de un trabajador, a partir del número de horas trabajadas, la tarifa por hora y la tasa de impuestos correspondiente.

## 💻 Tecnologías empleadas

Pseudocódigo estructurado

Python 3.x (para implementación)

Normativa PEP 8 para estilo y convención de código

## 👤 Autor

Agusrr-data

## 🔢 Versión

1.0.0

## ⚙️ Funcionamiento del algoritmo

### 1. Variables

- Se declaran las siguientes variables:

  - nombre_trabajador: string (nombre completo del trabajador)

  - horas_trabajadas: int (número de horas completas laboradas en el periodo de tiempo)

  - tarifa_hora: float (tarifa por hora de trabajo)

  - tasa_impuestos: float (porcentaje de impuestos en formato decimal)

  - ingreso_bruto: float (resultado de horas trabajadas \* tarifa hora)

  - impuestos: float (monto que se descuenta en ingreso bruto)

  - pago_neto: float (ingreso bruto menos impuestos)

### 2. Inicio y presentación

- Se muestra un mensaje de bienvenida indicando el propósito del sistema.

- Se solicita al usuario ingresar la información requerida.

### 3. Entrada de datos

- Se solicitan los siguientes datos al usuario:

  - Nombre completo del trabajador

  - Horas trabajadas durante la semana

  - Tarifa por hora

  - Tasa de impuestos (en formato decimal, por ejemplo: 0.16 para el 16%)

- Se implementaron validaciones para asegurarse de que:

  - Las horas sean mayores a 0

  - La tarifa por hora sea mayor a 0

  - La tasa de impuestos esté entre 0 y 1

### 4. Procesamiento

- El algoritmo realiza los siguientes cálculos:

  - ingreso_bruto = horas_trabajadas \* tarifa_hora

  - impuestos = ingreso_bruto \* tasa_impuestos

  - pago_neto = ingreso_bruto - impuestos

### 5. Salida

- Se imprime un resumen del resultado:

  - Nombre del trabajador

  - Ingreso bruto

  - Impuestos aplicados

  - Pago neto final, en formato monetario (MXN)

### 6. Finalización

- Se muestra un mensaje de cierre agradeciendo el uso del sistema.

## 🧠 Pseudocódigo

// ENTRADAS: nombre_trabajador (CADENA), horas_trabajadas (REAL), tarifa_hora (REAL), tasa_impuestos (REAL)

// SALIDAS: nombre_trabajador, ingreso_bruto, impuestos, pago_neto (REAL)

INICIO

    // Declaración de variables
    CADENA nombre_trabajador
    REAL horas_trabajadas, tarifa_hora, tasa_impuestos
    REAL ingreso_bruto, impuestos, pago_neto

    // Bienvenida
    IMPRIMIR "Bienvenido al sistema de cálculo de Pago Neto de un trabajador."
    IMPRIMIR "Por favor, ingrese los datos solicitados."

    // Entrada de datos
    IMPRIMIR "Ingrese el nombre completo del trabajador:"
    LEER nombre_trabajador

    IMPRIMIR "Ingrese las horas trabajadas en la semana:"
    LEER horas_trabajadas

    IMPRIMIR "Ingrese la tarifa por hora (MXN):"
    LEER tarifa_hora

    IMPRIMIR "Ingrese la tasa de impuestos (ej. 0.16 para 16%):"
    LEER tasa_impuestos

    // Validaciones
    SI horas_trabajadas < 0 O tarifa_hora < 0 O tasa_impuestos < 0 ENTONCES
        IMPRIMIR "Error: Entrada inválida. Verifique que los valores sean positivos."
        TERMINAR
    FIN SI

    // Cálculos
    ingreso_bruto ← horas_trabajadas * tarifa_hora
    impuestos ← ingreso_bruto * tasa_impuestos
    pago_neto ← ingreso_bruto - impuestos

    // Salida de resultados
    IMPRIMIR "Resumen de cálculo:"
    IMPRIMIR "Trabajador: ", nombre_trabajador
    IMPRIMIR "Ingreso bruto: ", ingreso_bruto, " MXN"
    IMPRIMIR "Impuestos aplicados: ", impuestos, " MXN"
    IMPRIMIR "Pago neto: ", pago_neto, " MXN"

    // Finalización
    IMPRIMIR "Gracias por utilizar el sistema. ¡Vuelva pronto!"

FIN

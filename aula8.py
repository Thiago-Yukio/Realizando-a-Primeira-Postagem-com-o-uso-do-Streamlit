#importar a biblioteca do stramlit
import streamlit as st

st.title('CALCULADORA')

num_1=st.number_input(
    label='digite o primeiro número:',format= '%0f')

num_2=st.number_input(label='digite o segundo número:',format='%0f')

#Operações
colunas=st.columns(4)

#Adição
with colunas[0]:
    if st.button(label='Adição',use_container_width=True):
        resultado=num_1+num_2
        st.write(f'O Resultado é {resultado}')

#Subtração
with colunas[1]:
    if st.button(label='Subtração',use_container_width=True):
        resultado = num_1 - num_2
        st.write(f'O Resultado é {resultado}')

#Multiplicação
with colunas[2]:
    if st.button(label='Multiplicação',use_container_width=True):
        resultado=num_1*num_2
        st.write(f'O Resultado é {resultado}')

#Divisão
with colunas[3]:
    if st.button(label='Divisão',use_container_width=True):
        resultado = num_1 /num_2
        st.write(f'O Resultado é {resultado}')
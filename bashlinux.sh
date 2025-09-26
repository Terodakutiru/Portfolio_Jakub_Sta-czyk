#!/bin/sh
echo "Witamy w programie autorstwa Stańczyka"
echo "Matematyka dla kidosów"
punktacja=0
punkt=1
punkt2=2
punkt3=3
echo "Program posiada 3 różne poziomy trudności, które punktowane są wprost proporcjonalnie do numeru poziomu(przykład z poziomu 3 jest za 3 punkty)"
start=$1
nick=$2
przedzial=$3

if [ $# -eq 0 ]
then
 echo "$0: Nie podano danych, program nie ruszy: spróbuj ./bashlinux.sh start twoj_nick poziom_trudnosci_1,2_lub_3"
 exit 1
elif [ $# -gt 3 ]
then
 echo "$0: Podano zbyt wiele danych, program nie ruszy: $@"
 exit 1
else
 echo "Zaczynamy zabawę"
fi

#read -p 'Podaj swój nick: ' nick
#read -p 'Wybierz przedział poziom:1,2,3: ' przedzial

#Pierwszy poziom trudności
if [ $przedzial -eq 1 ]
 then
 for i in 1 2 3
  do
  echo "Przykład pierwszy: 2+5=?"
  read p1
  if [ $p1 -eq 7 ]
   then
   echo "Gratulacje zdobywasz punkt"
   punktacja=$((punktacja + punkt))
   echo "liczba punktów: "$punktacja
   break
  else
   echo "liczba punktów: "$punktacja
   echo "Spróbuj pownownie(pamietaj ze do kazdego przykladu masz 3 podejscia)"
  fi
 done
 for j in 1 2 3
  do
  echo "Przykład drugi: 1+8=?"
  read p2
  if [ $p2 -eq 9 ]
   then
   echo "Gratulacje zdobywasz punkt"
   punktacja=$((punktacja + punkt))
   echo "liczba punktów: "$punktacja
   break
  else
   echo "liczba punktów: "$punktacja
   echo "Spróbuj pownownie(pamietaj ze do kazdego przykladu masz 3 podejscia)"
  fi
 done
 for k in 1 2 3
  do
  echo "Przykład trzeci: 3+3=?"
  read p3
  if [ $p3 -eq 6 ]
   then
   echo "Gratulacje zdobywasz punkt"
   punktacja=$((punktacja + punkt))
   echo "liczba punktów: "$punktacja
   break
  else
   echo "liczba punktów: "$punktacja
   echo "Spróbuj pownownie(pamietaj ze do kazdego przykladu masz 3 podejscia)"
  fi
 done
else
 echo "Przykłady o takim poziomie nie są teraz dostępne."
fi
#Poziom trudności 2
if [ $przedzial -eq 2 ]
 then
 for i in 1 2 3
  do
  echo "Przykład pierwszy: 9+10=?"
  read pp1
  if [ $pp1 -eq 19 ]
   then
   echo "Gratulacje zdobywasz dwa punkty"
   punktacja=$((punktacja + punkt2))
   echo "liczba punktów: "$punktacja
   break
  elif [ $pp1 -eq 21 ]
   then
   echo "U stupid"
  else
   echo "liczba punktów: "$punktacja
   echo "Spróbuj pownownie(pamietaj ze do kazdego przykladu masz 3 podejscia)"
  fi
 done
 for j in 1 2 3
  do
  echo "Przykład drugi: 12+23=?"
  read pp2
  if [ $pp2 -eq 35 ]
   then
   echo "Gratulacje zdobywasz dwa punkty"
   punktacja=$((punktacja + punkt2))
   echo "liczba punktów: "$punktacja
   break
  else
   echo "liczba punktów: "$punktacja
   echo "Spróbuj pownownie(pamietaj ze do kazdego przykladu masz 3 podejscia)"
  fi
 done
 for k in 1 2 3
   do
   echo "Przykład trzeci: 14+27=?"
   read pp3
   if [ $pp3 -eq 41 ]
    then
    echo "Gratulacje zdobywasz dwa punkty"
    punktacja=$((punktacja + punkt2))
    echo "liczba punktów: "$punktacja
    break
   else
    echo "liczba punktów: "$punktacja
    echo "Spróbuj pownownie(pamietaj ze do kazdego przykladu masz 3 podejscia)"
   fi
  done
fi
#Poziom trudności 3
if [ $przedzial -eq 3 ]
 then
 for i in 1 2 3
  do
  echo "Przykład pierwszy: 32+15+6=?"
  read ppp1
  if [ $ppp1 -eq 53 ]
   then
   echo "Gratulacje zdobywasz trzy punkty"
   punktacja=$((punktacja + punkt3))
   echo "liczba punktów: "$punktacja
   break
  else
   echo "liczba punktów: "$punktacja
   echo "Spróbuj pownownie(pamietaj ze do kazdego przykladu masz 3 podejscia)"
  fi
 done
 for j in 1 2 3
  do
  echo "Przykład drugi: 4+13+67=?"
  read ppp2
  if [ $ppp2 -eq 84 ]
   then
   echo "Gratulacje zdobywasz trzy punkty"
   punktacja=$((punktacja + punkt3))
   echo "liczba punktów: "$punktacja
   break
  else
   echo "liczba punktów: "$punktacja
   echo "Spróbuj pownownie(pamietaj ze do kazdego przykladu masz 3 podejscia)"
  fi
 done
 for k in 1 2 3
   do
   echo "Przykład trzeci: 24+5+11=?"
   read ppp3
   if [ $ppp3 -eq 40 ]
    then
    echo "Gratulacje zdobywasz trzy punkty"
    punktacja=$((punktacja + punkt3))
    echo "liczba punktów: "$punktacja
    break
   else
    echo "liczba punktów: "$punktacja
    echo "Spróbuj pownownie(pamietaj ze do kazdego przykladu masz 3 podejscia)"
   fi
  done
else
 echo "Przykłady o takim poziomie nie są teraz dostępne."
fi
#Wynik końcowy
nazwa="Nazwa"
poziom="Poziom"
punkty="Punkty"
wynik="$nazwa: $nick $poziom: $przedzial $punkty: $punktacja"
echo $wynik
echo "czy chcesz się pochwalic swoim wynikiem?(y/n)"
read czy
if [ $czy = y ]
then
 echo $wynik > wyniki.log
 read -p'podaj adres e-mail na który wysyłasz wyniki: ' mail
 echo "dziękuję za wspólną zabawę"
 sendmail $mail < wyniki.log
else
 echo "dziękuję za wspólną zabawę"
fi

print(''' 
                             .ee.
                     d"  "*$"    "c....
                   .F      ^c      $   *.
                """"*b      3      3F    .
              4       "     4      4"     c
                       b    J      @      $"*e
            .d$b.      $    F     d      .%  ^b
          4*    ^$     $   4     $      ."    ^.
          %       *    $   F   .P     .P       F
         4         r   $  J   zP    e*         L
         $  .      *   $  $  z"  .d"          d"*c
         d"  ^*e    r  $  $.z$..d"        .ed*   "r
        P       *.  *  4 e*"    *.  .ze$$*""      *
       J         ^c  $ ."        ^$"              4
       $           $ *$F         %.b .            "
       ^ .d**$e.    *c$           .$F "*$e.      d
        $      ^*e    $           'd$.     "*bd*"
                  ^*e.$           $$$^*
                      '.         4 3F  ^c
            .....   ..d$         $e$'.   *        d
        c .@"     """   $.   .  ez$F 3    "c     z
         *"           .$""$c. $$$" $  *     $$e$*F
         J       .ze$*"   d" 3" 4  4   *         $
         *     d*"      .P   $  J   F   b        $
         '    P        $"   4   P   b    b      z
          *  d       e"     "   %   $     "e..zP
           "e$      P      F   4    '         $
             ^     $      d    $     b
              b  c F      %    $      c     ."
               b.  $     4     $       *$$$*"
                ^***.    *.    $r    -^ 4
                    ^c    $ .   3.     .P
                      *$$***b    $*=..$"  Gilo94'
                              "*"
''')

print("Welcome to the Sunflower Quest!\nYour mission is to find the Sunflower 🌻")

option_1 = input('You\'re at the City Square. Where do you go? "Park" or "Mall"? ').lower()

if option_1 == "park":

    option_2 = input('Golden Hour is perfect. Do you "Photo" or "Scroll"? ').lower()

    if option_2 == "photo":

        option_3 = input('The photo revealed a flyer for a community bake-off. Do you "Bake" or "Order" ? ').lower()

        if option_3 == "bake":

            option_4 = input(
                'Time to decorate a cake to signal Prat. Choose a topper: "Purple", "White Rose", or "Chocolate": ').lower()

            if option_4 == "purple":
                print("Perfect signal! Prat spots the Sunflower 🌻 You win! 💞")
            elif option_4 == "white rose":
                print("Beautiful, but the signal wasn't clear. You walk past the sunflower. Game Over.")
            elif option_4 == "chocolate":
                print("Tasty, but no signal. Game Over.")

        else:
            print("Pre-made cakes sold out. The trail goes cold. Game Over.")

    else:
        print("You miss the flyer pinned on the board. Game Over.")

else:
    print("You get lost window-shopping and miss the clue. Game Over.")

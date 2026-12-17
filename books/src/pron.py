"""Sound-it-out pronunciations for page titles and read-aloud sentences.

Same style as the word lists: CAPITALS mark the stressed syllable, "zh" is the
s in "measure", "ahn / en / ohn" are nasal sounds. head() and say() in book.py
look titles and sentences up here, so a page shows a pronunciation as soon as
its text has an entry.
"""

TITLES = {
    # Bonjou!
    "Fwi": "FWEE", "Manje Ayisyen": "mahn-ZHAY ah-yees-YEN", "Legim": "lay-GEEM", "Lakay": "lah-KYE",
    "Fanmi": "fahn-MEE", "Koulè": "koo-LEH", "Chif": "SHEEF", "Kò mwen": "KOH mwen", "Bèt": "BET",
    "Konekte!": "koh-nek-TAY", "Mo pou aprann": "MOH poo ah-PRAHN", "Bonjou!": "bohn-ZHOO",
    # Respire ak Mwen
    "Pye Mango": "pyay MAHN-goh", "Respire": "reh-spee-RAY", "Ti pwason": "tee pwah-SOHN",
    "Ti chat": "tee SHAHT", "Papiyon": "pah-pee-YOHN", "Lanmè": "lahn-MEH", "Dousman": "doos-MAHN",
    # Ann Jwe Foutbòl!
    "Ekipman": "eh-keep-MAHN", "Teren an": "teh-REN ahn", "Moun yo": "MOON yoh", "Chofe kò ou": "shoh-FAY KOH oo",
    "Kouri ak boul la": "koo-REE ahk BOOL lah", "Choute!": "shoo-TAY", "Pase!": "pah-SAY",
    "Kenbe ekilib": "ken-BAY ay-kee-LEEB", "Gadyen an": "gah-DYEN ahn", "Gòl!": "GAWL", "Bwè dlo": "BWEH DLOH",
    "Byen jwe!": "BYEN ZHWAY", "Konte boul yo": "kohn-TAY BOOL yoh", "Labirent": "lah-bee-RENT", "Mayo pa m": "mah-YOH pah m",
}

SENTENCES = {
    # Bonjou!
    "Ki fwi ou pi renmen? Koloriye l!": "kee FWEE oo pee ren-MEN? koh-loh-ree-YAY l!",
    "Ki manje ou pi renmen? Koloriye l!": "kee mahn-ZHAY oo pee ren-MEN? koh-loh-ree-YAY l!",
    "Ki legim ou pi renmen? Koloriye l!": "kee lay-GEEM oo pee ren-MEN? koh-loh-ree-YAY l!",
    "Desinen chanm ou sou do paj la!": "day-see-NEN SHAHM oo soo DOH PAHZH lah!",
    "Kiyès ki nan fanmi ou? Desinen yo!": "kee-YES kee nahn fahn-MEE oo? day-see-NEN yoh!",
    "Koloriye chak foto ak koulè li!": "koh-loh-ree-YAY SHAHK foh-TOH ahk koo-LEH lee!",
    "Konte epi koloriye wonn yo!": "kohn-TAY ay-PEE koh-loh-ree-YAY WOHN yoh!",
    "Manyen tèt ou! Manyen pye ou!": "mahn-YEN TET oo! mahn-YEN PYAY oo!",
    "Ki bri chak bèt fè? Fè bri a!": "kee BREE SHAHK BET FEH? FEH BREE ah!",
    "Trase yon liy ant chak mo ak foto li.": "trah-SAY yohn LEE ahnt SHAHK MOH ahk foh-TOH lee.",
    # Respire ak Mwen
    "Kanpe dwat. Leve bra ou wo, tankou branch pye mango a. Respire!":
        "kahn-PAY DWAHT. lay-VAY BRAH oo WOH, tahn-KOO BRAHNSH pyay MAHN-goh ah. reh-spee-RAY!",
    "Chita dousman. Mete men ou sou vant ou. Respire byen fon.":
        "shee-TAH doos-MAHN. meh-TAY MEN oo soo VAHNT oo. reh-spee-RAY byen FOHN.",
    "Kouche sou vant ou. Lonje bra ou devan. Naje tankou yon ti pwason!":
        "koo-SHAY soo VAHNT oo. lohn-ZHAY BRAH oo deh-VAHN. nah-ZHAY tahn-KOO yohn tee pwah-SOHN!",
    "Mete men ou ak jenou ou atè. Fè do ou won tankou yon chat. Miyaw!":
        "meh-TAY MEN oo ahk zheh-NOO oo ah-TEH. FEH DOH oo WOHN tahn-KOO yohn SHAHT. mee-YAOW!",
    "Chita. Mete pla pye ou ansanm. Bat zèl ou dousman!":
        "shee-TAH. meh-TAY PLAH PYAY oo ahn-SAHM. BAHT ZEL oo doos-MAHN!",
    "Kanpe. Leve yon bra wo epi panche sou kote, tankou yon vag lanmè.":
        "kahn-PAY. lay-VAY yohn BRAH WOH ay-PEE pahn-SHAY soo koh-TAY, tahn-KOO yohn VAHG lahn-MEH.",
    "Kouche sou do ou. Fèmen je ou. Respire dousman, dousman.":
        "koo-SHAY soo DOH oo. feh-MEN ZHAY oo. reh-spee-RAY doos-MAHN, doos-MAHN.",
    # Ann Jwe Foutbòl!
    "Ki sa ou bezwen pou jwe? Koloriye l!": "kee SAH oo bez-WEN poo ZHWAY? koh-loh-ree-YAY l!",
    "Koloriye teren an vèt! Desinen yon jwè sou teren an.": "koh-loh-ree-YAY teh-REN ahn VET! day-see-NEN yohn ZHWEH soo teh-REN ahn.",
    "Kiyès ou ta renmen ye nan jwèt la?": "kee-YES oo tah ren-MEN YAY nahn ZHWET lah?",
    "Fè wonn ak bra ou. Leve jenou ou wo, youn apre lòt!": "FEH WOHN ahk BRAH oo. lay-VAY zheh-NOO oo WOH, YOON ah-PRAY LOHT!",
    "Kouri dousman ak boul la. Pouse l ak ti kou pye!": "koo-REE doos-MAHN ahk BOOL lah. poo-SAY l ahk tee KOO PYAY!",
    "Gade boul la. Balanse janm ou epi choute!": "gah-DAY BOOL lah. bah-lahn-SAY ZHAHM oo ay-PEE shoo-TAY!",
    "Pase boul la bay zanmi ou. Nou jwe ansanm!": "pah-SAY BOOL lah BYE zahn-MEE oo. NOO ZHWAY ahn-SAHM!",
    "Mete yon pye sou boul la. Lonje bra ou. Konte jiska senk!": "meh-TAY yohn PYAY soo BOOL lah. lohn-ZHAY BRAH oo. kohn-TAY zhees-KAH SENK!",
    "Gadyen an kenbe boul la ak de men l. Ou ka kenbe l tou?": "gah-DYEN ahn ken-BAY BOOL lah ahk DAY MEN l. oo KAH ken-BAY l TOO?",
    "Gòl! Leve bra ou, sote epi danse!": "GAWL! lay-VAY BRAH oo, soh-TAY ay-PEE dahn-SAY!",
    "Bwè dlo epi pran souf ou. Respire dousman.": "BWEH DLOH ay-PEE PRAHN SOOF oo. reh-spee-RAY doos-MAHN.",
    "Bay zanmi ou senk! Di: Byen jwe!": "BYE zahn-MEE oo SENK! DEE: BYEN ZHWAY!",
    "Konte boul yo. Ekri chif la nan bwat la.": "kohn-TAY BOOL yoh. ay-KREE SHEEF lah nahn BWAHT lah.",
    "Ede boul la rive nan gòl la!": "ay-DAY BOOL lah ree-VAY nahn GAWL lah!",
    "Desinen mayo pa w! Ekri non ou ak nimewo ou.": "day-see-NEN mah-YOH pah w! ay-KREE NOHN oo ahk nee-may-WOH oo.",
}

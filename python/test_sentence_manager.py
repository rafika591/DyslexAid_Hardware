from sentence_manager import SentenceManager

manager = SentenceManager()

print("=" * 50)
print("TOTAL SENTENCES")
print("=" * 50)

print(manager.total_sentences())

print()

while not manager.is_finished():

    print("------------------------------")

    print("ID :", manager.get_current_id())

    print("Sentence :")

    print(manager.get_current_text())

    print()

    manager.next_sentence()

print("=" * 50)
print("ALL SENTENCES COMPLETED")
print("=" * 50)
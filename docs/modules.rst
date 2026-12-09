Softwarové moduly a třídy
=========================

Ovladače hardwaru (``lib/``)
----------------------------

Stepper motor (``stepper``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~
.. automodule:: stepper
   :members:
   :undoc-members:
   :show-inheritance:

Rotační enkodér (``encoder``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
.. automodule:: encoder
   :members:
   :undoc-members:
   :show-inheritance:

Bzučák (``buzzer``)
~~~~~~~~~~~~~~~~~~~
.. automodule:: buzzer
   :members:
   :undoc-members:
   :show-inheritance:

Stavová RGB LED (``status_led``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
.. automodule:: status_led
   :members:
   :undoc-members:
   :show-inheritance:

OLED displej (``SH1106``)
~~~~~~~~~~~~~~~~~~~~~~~~~
.. automodule:: SH1106
   :members:
   :undoc-members:
   :show-inheritance:

Aplikační vrstva a konfigurace
------------------------------

Konfigurace systému (``config``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
.. automodule:: config
   :members:
   :undoc-members:

Hlavní aplikace (``main``)
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. py:currentmodule:: main

.. py:function:: init_display()

   Inicializuje 1,3" OLED displej přes sběrnici ``SoftI2C`` (100 kHz).
   Při výpadku nebo nepřipojeném displeji vypíše varování do konzole a vrátí ``None``,
   aby zbytek systému fungoval bez omezení.

   :returns: Instance :class:`SH1106.SH1106_I2C` nebo ``None`` při chybě.

.. py:function:: task_motor()

   Asynchronní úloha (125–1000 Hz) pro řízení krokového motoru.
   Vyzvedává změnu polohy z enkodéru (``encoder.get_delta()``), přičítá ji k cílové
   poloze a generuje kroky podle zvoleného rychlostního profilu.

.. py:function:: task_buttons()

   Asynchronní úloha (100 Hz / 10 ms) pro obsluhu vstupů.
   Vyhodnocuje krátký stisk tlačítka enkodéru (přepnutí rychlosti), dvojklik do 450 ms
   (manuální re-kalibrace do nuly), dlouhý stisk ≥ 0,6 s (zapnutí/vypnutí driveru)
   a koncový mikrospínač s 30ms softwarovým debouncem.

.. py:function:: task_oled()

   Asynchronní úloha (~6,7 Hz / 150 ms) pro překreslování OLED displeje.
   Během dojezdu motoru potlačuje překreslování průběžné polohy ``Akt:``, aby přenos
   po ``SoftI2C`` neblokoval krokování, a zachytává výjimky ``OSError`` při rušení.

.. py:function:: task_led()

   Asynchronní úloha (10 Hz / 100 ms) pro aktualizaci stavové RGB LED podle stavu
   povolení driveru a zvolené rychlosti.

.. py:function:: task_buzzer()

   Asynchronní úloha (50 Hz / 20 ms) pro neblokující časování a vypínání pasivního bzučáku.

.. py:function:: main()

   Spustí všechny souběžné ``uasyncio`` úlohy systému pomocí ``asyncio.gather()``.

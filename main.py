from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

class BMIApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=30, spacing=15)
        
        self.weight_input = TextInput(hint_text='Weight in kg (e.g. 70)', input_filter='float', multiline=False, font_size='20sp')
        self.height_input = TextInput(hint_text='Height in cm (e.g. 175)', input_filter='float', multiline=False, font_size='20sp')
        
        calc_btn = Button(text='Calculate BMI', font_size='22sp', background_color=(0.1, 0.6, 0.3, 1))
        calc_btn.bind(on_press=self.calculate_bmi)
        
        self.result_label = Label(text='Enter weight and height', font_size='22sp')
        
        layout.add_widget(self.weight_input)
        layout.add_widget(self.height_input)
        layout.add_widget(calc_btn)
        layout.add_widget(self.result_label)
        return layout

    def calculate_bmi(self, instance):
        try:
            w = float(self.weight_input.text)
            h = float(self.height_input.text) / 100
            bmi = w / (h * h)
            
            if bmi < 18.5:
                status = "Underweight"
            elif bmi < 25:
                status = "Normal weight"
            elif bmi < 30:
                status = "Overweight"
            else:
                status = "Obese"
                
            self.result_label.text = f"BMI: {bmi:.1f} ({status})"
        except:
            self.result_label.text = "Please enter valid numbers"

if __name__ == '__main__':
    BMIApp().run()
